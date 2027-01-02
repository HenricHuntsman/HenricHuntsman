import io
import json
import unittest
from urllib.error import HTTPError, URLError
from unittest.mock import patch
import fetch_public_repositories as f


def row(n, private=False, fork=False):
    return {"html_url": f"https://github.com/HenricHuntsman/project-{n}", "private": private, "fork": fork, "other": "not exported"}


def opener(pages):
    def read(req, timeout):
        assert timeout == 20
        return io.BytesIO(json.dumps(pages.pop(0)).encode())
    return read


class MetadataTests(unittest.TestCase):
    def test_public_projection(self):
        r = f.fetch_public(opener=opener([[row(1, True), row(2, fork=True)]]))
        self.assertEqual(r, [{"html_url": row(2)["html_url"], "private": False, "fork": True}])
    def test_pagination_and_token(self):
        calls = []
        pages = [[row(n) for n in range(100)], [row(100)]]
        def read(req, timeout):
            calls.append(req)
            return opener(pages)(req, timeout)
        self.assertEqual(len(f.fetch_public("test-token", read)), 101)
        self.assertIn("page=2", calls[-1].full_url)
        self.assertEqual(calls[0].get_header("Authorization"), "Bearer test-token")
    def test_empty_fails(self):
        with self.assertRaisesRegex(ValueError, "no public"):
            f.fetch_public(opener=opener([[]]))
    def test_error_object_fails(self):
        with self.assertRaisesRegex(ValueError, "shape"):
            f.fetch_public(opener=opener([{"message": "rate limit"}]))
    def test_bad_visibility_fails(self):
        with self.assertRaisesRegex(ValueError, "visibility"):
            f.fetch_public(opener=opener([[{"private": "false"}]]))
    def test_bad_fork_fails(self):
        item = row(1)
        item["fork"] = None
        with self.assertRaisesRegex(ValueError, "metadata"):
            f.fetch_public(opener=opener([[item]]))
    def test_duplicate_fails(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            f.fetch_public(opener=opener([[row(1), row(1)]]))
    def test_http_failure_redacted(self):
        def read(req, timeout):
            raise HTTPError(req.full_url, 403, "private secret", {}, None)
        with self.assertRaisesRegex(ValueError, "HTTP 403") as e:
            f.fetch_public("token-secret", read)
        self.assertNotIn("secret", str(e.exception))
    def test_network_failure_redacted(self):
        def read(req, timeout):
            raise URLError("private secret")
        with self.assertRaisesRegex(ValueError, "valid GitHub JSON") as e:
            f.fetch_public(opener=read)
        self.assertNotIn("secret", str(e.exception))
    def test_pagination_limit(self):
        with patch.object(f, "MAX_PAGES", 1):
            with self.assertRaisesRegex(ValueError, "safety limit"):
                f.fetch_public(opener=opener([[row(n) for n in range(100)]]))
    def test_bad_json(self):
        with self.assertRaisesRegex(ValueError, "valid GitHub JSON"):
            f.fetch_public(opener=lambda *_args, **_kwargs: io.BytesIO(b"not JSON"))
    def test_external_url_fails(self):
        item = row(1)
        item["html_url"] = "https://example.com/private"
        with self.assertRaisesRegex(ValueError, "metadata"):
            f.fetch_public(opener=opener([[item]]))


if __name__ == "__main__":
    unittest.main()
