"""The stand-in account server of ../do-the-work, for an account that has no brand and no check yet.

The wording of the empty reply is ours, not copied from the real server.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "do-the-work"))
import stand_in_server as server  # noqa: E402


def call(name, args, state):
    if name == "run_free_check" and args.get("website"):
        return {"state": "preparing", "message": "Your free check is being prepared. Call again in about a minute."}
    return {"state": "no_brand", "teams": [], "message": "This account has no brand yet. Run the free check to add one."}


server.call = call
server.serve()
