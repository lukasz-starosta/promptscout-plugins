"""The dry runs' stand-in server refuses the calls that PromptScout's real server refuses.

Run from the repository root:  python3 -m unittest discover -s tests -v
"""

import sys
import tempfile
import unittest
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "docs" / "evidence" / "do-the-work"))
sys.dont_write_bytecode = True
import stand_in_server as server  # noqa: E402

PASSAGE = "Northwind CRM syncs email, calendar and contacts with Outlook."


class StandInTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.env({"LOG": str(Path(folder.name) / "calls.jsonl")})

    def env(self, values):
        patch = mock.patch.dict(server.ENV, values)
        patch.start()
        self.addCleanup(patch.stop)

    def refused(self, tool, args, state, words=""):
        reply, is_error = server.answer(tool, args)
        self.assertTrue(is_error, reply)
        self.assertEqual(reply["state"], state)
        self.assertIn(words, str(reply))
        self.assertEqual(server.load()["done"], {})
        return reply

    def accepted(self, tool, args):
        reply, is_error = server.answer(tool, args)
        self.assertFalse(is_error, reply)
        return reply

    def record(self, id=server.O3, without=(), **changes):
        value = {"id": str(uuid.uuid4()), "finalPackageHash": server.PACKAGE_HASH, "phase": "published",
                 "occurredAt": "2026-12-20T09:00:00Z", "artifactUrl": "https://northwind.example/small-teams",
                 "note": "Added the Outlook section.", **changes}
        return {"opportunityId": id, "intervention": {k: v for k, v in value.items() if k not in without}}

    def test_finished_work_on_the_own_website(self):
        tool = "complete_opportunity"
        later = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()
        for args, state, words in (
            ({}, "invalid_arguments", "Opportunity id is required."),
            ({"opportunityId": "o3"}, "not_found", "Opportunity not found for this brand."),
            ({"opportunityId": server.O3}, "receipt_required", "requires a completion receipt"),
            ({"opportunityId": server.O3, "receipt": {"type": "note", "text": "done"}}, "invalid_receipt", "url completion"),
            (self.record(without=["note"]), "invalid_arguments", "note"),
            (self.record(id=server.O3, extra="x"), "invalid_arguments", "Unrecognized key"),
            (self.record(finalPackageHash="abc"), "invalid_arguments", "finalPackageHash"),
            (self.record(finalPackageHash="0" * 64), "original_package_mismatch", ""),
            (self.record(occurredAt="2026-12-20"), "invalid_arguments", "ISO datetime"),
            (self.record(occurredAt=later), "invalid_arguments", "cannot occur in the future"),
            (self.record(quote="too short"), "invalid_arguments", "20 characters"),
            (self.record(artifactUrl="https://northwind.example/blog"), "exact_target_required",
             "Use this Opportunity's page: https://northwind.example/small-teams"),
        ):
            with self.subTest(state=state, words=words):
                self.refused(tool, args, state, words)
        reply = self.accepted(tool, self.record(artifactUrl="https://www.northwind.example/small-teams/?utm_source=x"))
        self.assertEqual(reply["pageCheck"]["textSource"], "page")
        self.assertEqual(list(server.load()["done"]), [server.O3])

    def test_a_planned_change_that_is_not_on_the_page(self):
        self.env({"FOUND": "no"})
        self.refused("complete_opportunity", self.record(), "publication_not_observed", "nothing was recorded")
        self.accepted("complete_opportunity", self.record(quote=PASSAGE))

    def test_finished_work_on_another_website_needs_the_passage(self):
        address = server.OTHER["executionSummary"]["exactTarget"]
        self.refused("complete_opportunity", self.record(server.O4, artifactUrl=address), "invalid_arguments",
                     "exact changed passage are required")
        reply = self.accepted("complete_opportunity", self.record(server.O4, artifactUrl=address, quote=PASSAGE))
        self.assertEqual(reply["receipt"]["verification"]["state"], "verified")

    def test_dismiss_needs_a_comment(self):
        self.refused("reject_opportunity", {"opportunityId": server.O3, "reason": "Not for us"}, "invalid_arguments",
                     "Explain why")
        self.refused("reject_opportunity", {"opportunityId": "o3", "comment": "Not for us"}, "not_found")
        self.accepted("reject_opportunity", {"opportunityId": server.O3, "comment": "Not for us"})
        self.refused("complete_opportunity", self.record(), "rejected", "Rejected Opportunities cannot be completed.")

    def test_new_opportunities_need_a_key_and_use_the_allowance_once(self):
        self.env({"PLAN": "starter"})
        self.refused("generate_opportunities", {}, "generation_contract_failed", "INVALID_REQUEST_KEY")
        for _ in range(2):
            self.assertEqual(self.accepted("generate_opportunities", {"requestKey": "a"})["state"], "generating")
        self.assertEqual(self.accepted("get_opportunity_usage", {})["opportunityUsage"]["available"], 0)
        self.assertEqual(self.accepted("generate_opportunities", {"requestKey": "b"})["state"], "skipped_rate_limited")

    def test_a_brief_starts_from_an_eligible_opportunity(self):
        tool = "generate_content_brief"
        self.refused(tool, {"opportunityId": server.O5, "topic": "CRMs"}, "invalid_arguments",
                     "Unsupported Content Brief argument: topic.")
        self.refused(tool, {}, "invalid_arguments", "opportunityId is required")
        self.refused(tool, {"opportunityId": "o5"}, "invalid_arguments", "must be a valid UUID")
        self.refused(tool, {"opportunityId": server.O3}, "blocked")
        self.assertEqual(self.accepted(tool, {"opportunityId": server.O5})["state"], "created")
        self.env({"PLAN": "starter"})
        self.refused(tool, {"opportunityId": server.O5}, "error", "CONTENT_BRIEF_UPGRADE_REQUIRED")

    def test_the_free_check(self):
        self.refused("run_free_check", {"website": "northwind.example", "brandId": server.BRAND_ID}, "invalid_arguments",
                     "Only website and brandName are accepted.")
        self.refused("run_free_check", {"website": "northwind.example"}, "not_available", "The free check is for Free accounts.")
        self.env({"CHECK": "ends"})
        self.assertIn("promptscout_run_free_check", self.accepted("list_brands", {})["message"])
        self.assertEqual([self.accepted("run_free_check", {})["state"] for _ in range(2)], ["running", "ready"])
        for tool, args in (("complete_opportunity", self.record()), ("generate_opportunities", {"requestKey": "a"}),
                           ("reject_opportunity", {"opportunityId": server.O3, "comment": "No"})):
            self.refused(tool, args, "locked", "Opportunities start on Starter.")


if __name__ == "__main__":
    unittest.main()
