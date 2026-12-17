"""Synthetic regression tests. No production resource values are needed."""

import json
import unittest
from base64 import b64encode

from check_resources import check_list, check_manifest


class ResourceTests(unittest.TestCase):
    def test_slots(self):
        value = {"x": "AES-256-GCM", "w": "PBKDF2-HMAC-SHA256", "n": 210000}
        for field, size in zip("abcd", (16, 12, 5, 16)):
            value[field] = b64encode(bytes(size)).decode()
        doc = {"a": "a", "aa": "b", "h": "sha256:" + "0" * 64, "n": "", "nn": "",
               "r": [{"i": "a", "ii": "active", "v": value},
                     {"i": "b", "ii": "next", "v": value.copy()}]}
        check_manifest(json.dumps(doc))
        for field, bad in (("b", "AAAA"), ("c", "!"), ("d", ""), ("n", False)):
            with self.subTest(field=field), self.assertRaises(ValueError):
                doc["r"][1]["v"] = {**value, field: bad}
                check_manifest(json.dumps(doc))
        doc["r"][1] = doc["r"][0]
        with self.assertRaises(ValueError):
            check_manifest(json.dumps(doc))

    def test_duplicate_fields(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON field"):
            check_manifest('{"a":"a","a":"b"}')

    def test_domains(self):
        check_list(["one.example", "two.example"], True)
        for lines in ([], ["bad..example"], ["one.example", "ONE.example"]):
            with self.assertRaises(ValueError):
                check_list(lines, True)

    def test_identifiers(self):
        entry = "00000000-0000-0000-0000-000000000001, Test"
        check_list([entry], False)
        for lines in ([entry, entry], ["bad, Test"], [entry.split(",")[0]]):
            with self.assertRaises(ValueError):
                check_list(lines, False)
