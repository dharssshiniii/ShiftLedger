import unittest
import itertools
from unittest.mock import patch
from fastapi.testclient import TestClient
import core
from main import app

client = TestClient(app)


class Tests(unittest.TestCase):
    @patch.dict("os.environ", {"LOCAL_INFERENCE": "1"})
    @patch("core.httpx.post")
    def test_hosted_inference(self, post):
        core.classify_one.cache_clear()
        self.addCleanup(core.classify_one.cache_clear)
        post.return_value.json.return_value = {"content": " open"}
        self.assertEqual(core.classify_one("Awaiting inspection"), "open")
        self.assertEqual(post.call_args.args[0], "http://127.0.0.1:8081/completion")
        post.return_value.json.return_value = {"content": "invented"}
        with self.assertRaises(ValueError):
            core.classify_one("No reliable status")

    def test_history(self):
        result = client.post("/runs",json={"data":core.sample}).json()
        self.assertEqual(client.get("/runs/"+result["id"]).json(),result["report"])

    def test_invalid(self):
        for data in ["","bad","a"*2001]:
            self.assertEqual(client.post("/runs",json={"data":data}).status_code,422)

    def test_form(self):
        self.assertIn("Saved JSON",client.post("/",data={"data":core.sample}).text)

    def test_outage(self):
        with patch("main.sql.connect",side_effect=ValueError):
            self.assertEqual(client.post("/",data={"data":core.sample}).status_code,503)

    def test_logic(self):
        if hasattr(core,"match"):
            for options in itertools.product(["A","B","AB"],repeat=3):
                jobs = dict(enumerate(options))
                for stock in ["","A","AB","ABB","AAA"]:
                    best = 0
                    for choice in itertools.product(range(-1,len(stock)),repeat=3):
                        used = [x for x in choice if x>=0]
                        if len(set(used))==len(used) and all(x<0 or stock[x] in options[i] for i,x in enumerate(choice)):
                            best=max(best,len(used))
                    self.assertEqual(len(core.match(jobs,stock)),best)
            self.assertEqual(core.analyze(core.sample)["One extra unit covers another job"],"C or D")
        else:
            with self.assertRaises(ValueError):
                core.Labels(states=["invented"])
            with patch("core.classify",return_value=["done"]):
                with self.assertRaises(RuntimeError):
                    core.analyze(core.sample,True)
            self.assertEqual(core.analyze("A-1 done\nA-1 pending")["Mixed status tickets"],1)
