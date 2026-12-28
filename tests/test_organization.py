import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app
from organization import ROLES, CTO_ROLES, route

class OrganizationTests(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(len(ROLES), 52)
        self.assertEqual(len(CTO_ROLES), 38)
        self.assertEqual(route("CEO", ["Frontend Developer"]), ["CTO"])
        self.assertEqual(route("CTO", ["HR", "Backend Developer", "CEO"]), ["Backend Developer"])
    def test_workflow(self):
        outputs = iter([
            {"message":"Build website", "next":["Frontend Developer"]},
            {"message":"Choose specialists", "next":["Frontend Developer","Backend Developer"]},
            {"message":"Frontend draft", "artifact":"<html>draft</html>"},
            {"message":"Backend draft"},
            {"message":"No paid services", "estimated_cost":0},
            {"message":"Proposal within budget", "verdict":"approve"}
        ])
        with TemporaryDirectory() as tmp, patch.object(app,"ROOT",Path(tmp)), patch.object(app,"ask",side_effect=lambda *a:next(outputs)):
            r=app.create(app.Task(goal="Build a website"))
            while r["status"]=="running":
                r=app.step(r["id"])
            self.assertEqual([m["role"] for m in r["messages"]],["CEO","CTO","Frontend Developer","Backend Developer","CFO","Auditor"])
            self.assertEqual(r["status"],"awaiting_approval")
            self.assertEqual(app.approve(r["id"])["status"],"approved")
if __name__=="__main__": unittest.main()

class DemoTests(unittest.TestCase):
    def test_demo_without_api(self):
        with TemporaryDirectory() as tmp, patch.object(app,"ROOT",Path(tmp)), patch.object(app,"ask",side_effect=AssertionError("Demo must not contact provider")):
            r=app.create(app.Task(goal="Build website",demo=True))
            while r["status"]=="running":
                r=app.step(r["id"])
            self.assertEqual(r["status"],"awaiting_approval")
            self.assertEqual(r["calls"],7)
            self.assertTrue(all(m["text"].startswith("DEMO:") for m in r["messages"]))
    def test_budget_rejection(self):
        with TemporaryDirectory() as tmp, patch.object(app,"ROOT",Path(tmp)), patch.object(app,"ask",side_effect=lambda role,*a: {"message":"review","estimated_cost":100,"verdict":"approve"}):
            r=app.create(app.Task(goal="Budget check",budget=0))
            while r["status"]=="running":
                r=app.step(r["id"])
            self.assertEqual(r["status"],"needs_review")
            self.assertLessEqual(r["calls"],12)
