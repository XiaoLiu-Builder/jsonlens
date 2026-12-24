import unittest

from jsonlens.core import parse_json, parse_jsonl, resolve, stats_json, stats_jsonl

DOC = '{"name":"demo","tags":["a","b"],"meta":{"n":3}}'


class TestParse(unittest.TestCase):
    def test_valid_json(self):
        data, err = parse_json(DOC)
        self.assertIsNone(err)
        self.assertEqual(data["name"], "demo")

    def test_invalid_json(self):
        data, err = parse_json("{not json")
        self.assertIsNone(data)
        self.assertTrue(err)

    def test_jsonl_with_bad_row(self):
        rows, errors = parse_jsonl('{"a":1}\n{bad}\n{"b":2}')
        self.assertEqual(len(rows), 2)
        self.assertEqual(len(errors), 1)


class TestResolve(unittest.TestCase):
    def test_nested_and_index(self):
        data, _ = parse_json(DOC)
        self.assertEqual(resolve(data, "tags.0"), "a")
        self.assertEqual(resolve(data, "meta.n"), 3)

    def test_missing_path_raises(self):
        data, _ = parse_json(DOC)
        with self.assertRaises((KeyError, IndexError, TypeError)):
            resolve(data, "tags.9")


class TestStats(unittest.TestCase):
    def test_stats_json(self):
        data, _ = parse_json(DOC)
        s = stats_json(data)
        self.assertEqual(s["top_level_keys"], 3)
        self.assertIn("object", s["types"])
        self.assertGreaterEqual(s["depth"], 2)

    def test_stats_jsonl(self):
        rows, _ = parse_jsonl('{"a":1,"x":true}\n{"a":2,"y":"hi"}')
        s = stats_jsonl(rows)
        self.assertEqual(s["rows"], 2)
        self.assertEqual(s["fields"], ["a", "x", "y"])


if __name__ == "__main__":
    unittest.main()
