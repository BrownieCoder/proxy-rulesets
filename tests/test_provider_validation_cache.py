"""Regression coverage for bounded, content-keyed public provider caches."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import generate_catalog
import public_app
import siri_ai
import validate

CACHES = (generate_catalog._read_rules, siri_ai._domain_rules,
          public_app._provider_domain_rules)


class ProviderValidationCache(unittest.TestCase):
    def setUp(self):
        self.clear_caches()
        self.addCleanup(self.clear_caches)

    @staticmethod
    def clear_caches():
        for cache in CACHES:
            cache.cache_clear()

    def test_complete_provider_working_set_stays_warm(self):
        manifests = json.loads((ROOT / 'sources.json').read_text(encoding='utf-8'))
        manifests.update(json.loads((ROOT / 'local-rulesets.json').read_text(encoding='utf-8')))
        texts = tuple(dict.fromkeys((ROOT / record['path']).read_text(encoding='utf-8')
                                    for record in manifests.values()))
        # Use real distinct payloads, not a hard-coded provider count or timing
        # threshold. If the catalog outgrows the cache this fails deterministically.
        for cache in CACHES:
            with self.subTest(cache=cache.__name__):
                self.clear_caches()
                for text in texts:
                    cache(text)
                cold = cache.cache_info()
                self.assertEqual(cold.misses, len(texts))
                for text in texts:
                    cache(text)
                warm = cache.cache_info()
                self.assertEqual(warm.misses, cold.misses)
                self.assertEqual(warm.hits - cold.hits, len(texts))

    def test_real_validators_and_catalog_reuse_models(self):
        # Exercise both legacy and opt-in App consumers, then the catalog's
        # strict reader, as in the staged sync validation path.
        def sweep():
            validate.validate_taobao(ROOT)
            validate.validate_meipian(ROOT)
            return generate_catalog.build(ROOT)

        first = sweep()
        cold = [cache.cache_info() for cache in CACHES]
        self.assertEqual(sweep(), first)
        for cache, previous in zip(CACHES, cold):
            with self.subTest(cache=cache.__name__):
                self.assertGreater(previous.misses, 0)
                current = cache.cache_info()
                self.assertEqual(current.misses, previous.misses)
                self.assertGreater(current.hits, previous.hits)

    def test_edits_invalid_contents_and_restore_do_not_reuse_stale_models(self):
        original = 'payload:\n  - DOMAIN,first.example.org\n'
        changed = original.replace('first', 'other')
        invalid = changed + '# invalid character \x00\n'
        with tempfile.TemporaryDirectory() as tmp:
            left = Path(tmp) / 'left.yaml'
            right = Path(tmp) / 'right.yaml'

            def assert_payload(path, host, absent):
                text = path.read_text(encoding='utf-8')
                self.assertEqual(generate_catalog.read_rules(text), ['DOMAIN,' + host])
                for model in (siri_ai.read_domain_rules(path), public_app._provider_domain_rules(text)):
                    self.assertTrue(model.matches(host))
                    self.assertFalse(model.matches(absent))

            left.write_text(original, encoding='utf-8')
            right.write_text(changed, encoding='utf-8')
            assert_payload(left, 'first.example.org', 'other.example.org')
            assert_payload(right, 'other.example.org', 'first.example.org')
            left.write_text(changed, encoding='utf-8')
            assert_payload(left, 'other.example.org', 'first.example.org')
            left.write_text(invalid, encoding='utf-8')
            readers = (lambda: generate_catalog.read_rules(left.read_text(encoding='utf-8')),
                       lambda: siri_ai.read_domain_rules(left),
                       lambda: public_app._provider_domain_rules(left.read_text(encoding='utf-8')))
            for reader in readers:
                with self.assertRaises(ValueError):
                    reader()
            # A failed parse must not populate a successful cache entry.
            for cache in CACHES:
                size = cache.cache_info().currsize
                with self.assertRaises(ValueError):
                    cache(invalid)
                self.assertEqual(cache.cache_info().currsize, size)
            left.write_text(original, encoding='utf-8')
            assert_payload(left, 'first.example.org', 'other.example.org')
            assert_payload(right, 'other.example.org', 'first.example.org')

    def test_caches_remain_bounded_and_evict_old_contents(self):
        for cache in CACHES:
            with self.subTest(cache=cache.__name__):
                self.clear_caches()
                capacity = cache.cache_info().maxsize
                self.assertIsNotNone(capacity)
                self.assertGreater(capacity, 0)
                for index in range(capacity + 1):
                    cache(f'payload:\n  - DOMAIN,entry-{index}.example.org\n')
                before = cache.cache_info()
                self.assertEqual(before.currsize, capacity)
                cache('payload:\n  - DOMAIN,entry-0.example.org\n')
                self.assertEqual(cache.cache_info().misses, before.misses + 1)
                self.assertEqual(cache.cache_info().currsize, capacity)


if __name__ == '__main__':
    unittest.main()
