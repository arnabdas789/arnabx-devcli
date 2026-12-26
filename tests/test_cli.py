import unittest, json
from arnabx_cli.main import fmt_json, b64_op, gen_pass

class TestArnabXCLI(unittest.TestCase):
    def test_json(self):
        self.assertEqual(json.loads(fmt_json('{"a":1}')), {"a": 1})
    def test_b64(self):
        enc = b64_op("encode", "ArnabX")
        self.assertEqual(b64_op("decode", enc), "ArnabX")
    def test_pass(self):
        self.assertEqual(len(gen_pass(24)), 24)

if __name__ == "__main__": unittest.main()
