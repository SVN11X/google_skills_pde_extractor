"""Offline tests for path URL rules and the certifications registry."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import skills_paths as sp


class ParsePathUrlTests(unittest.TestCase):
    def test_accepts_both_skills_sites(self):
        self.assertEqual(
            sp.parse_path_url('https://partner.skills.google/paths/82/'),
            ('partner.skills.google', '82', 'https://partner.skills.google/paths/82'),
        )
        self.assertEqual(sp.parse_path_url('16')[2], 'https://www.skills.google/paths/16')

    def test_rejects_other_hosts_ports_and_queries(self):
        for url in (
            'https://evil.skills.google/paths/82',
            'https://partner.skills.google:8443/paths/82',
            'https://user@partner.skills.google/paths/82',
            'https://partner.skills.google/paths/82?x=1',
            'http://partner.skills.google/paths/82',
        ):
            with self.subTest(url=url), self.assertRaises(ValueError):
                sp.parse_path_url(url)

    def test_default_out_dir_keeps_paths_apart(self):
        self.assertEqual(sp.default_out_dir(sp.LEGACY_PDE_URL), sp.DEFAULT_OUT_DIR)
        self.assertEqual(sp.DEFAULT_OUT_DIR, Path('certifications') / 'pde_path_16')
        self.assertEqual(
            sp.default_out_dir('https://partner.skills.google/paths/82', 'pcd'),
            Path('certifications') / 'pcd_path_82',
        )
        self.assertEqual(
            sp.default_out_dir('https://partner.skills.google/paths/16'),
            Path('certifications') / 'path_16',
        )


class RegistryTests(unittest.TestCase):
    def test_add_find_and_update_certification(self):
        with tempfile.TemporaryDirectory() as td:
            registry = Path(td) / 'certifications.json'
            paths_txt = Path(td) / 'paths.txt'
            paths_txt.write_text('# note\nhttps://www.skills.google/paths/16\n', encoding='utf-8')

            entry = sp.add_certification('PCD', 'Cloud Developer', 'https://partner.skills.google/paths/82/',
                                         registry_path=registry, paths_txt=paths_txt)
            self.assertEqual(entry['slug'], 'pcd')
            self.assertEqual(entry['out_dir'], 'certifications/pcd_path_82')
            sp.add_certification('pcd', 'Professional Cloud Developer', 'https://partner.skills.google/paths/82',
                                 registry_path=registry, paths_txt=paths_txt)

            certs = sp.load_certifications(registry)
            self.assertEqual([c['name'] for c in certs], ['Professional Cloud Developer'])
            self.assertEqual(sp.get_certification('PCD', registry)['path_url'], 'https://partner.skills.google/paths/82')
            found = sp.find_certification_by_url('https://partner.skills.google/paths/82/', registry)
            self.assertEqual(found['slug'], 'pcd')
            self.assertIsNone(sp.find_certification_by_url('https://www.skills.google/paths/82', registry))
            lines = paths_txt.read_text(encoding='utf-8').splitlines()
            self.assertEqual(lines.count('https://partner.skills.google/paths/82'), 1)
            self.assertIn('https://www.skills.google/paths/16', lines)

    def test_rejects_bad_slug_and_unknown_cert(self):
        with tempfile.TemporaryDirectory() as td:
            registry = Path(td) / 'certifications.json'
            with self.assertRaises(ValueError):
                sp.add_certification('../x', 'X', '82', registry_path=registry, paths_txt=None)
            with self.assertRaises(KeyError):
                sp.get_certification('pcd', registry)

    def test_rejects_malformed_registry(self):
        with tempfile.TemporaryDirectory() as td:
            registry = Path(td) / 'certifications.json'
            registry.write_text(json.dumps({'certifications': {}}), encoding='utf-8')
            with self.assertRaises(ValueError):
                sp.load_certifications(registry)

    def test_shipped_registry_lists_pde_and_pcd(self):
        certs = {c['slug']: c for c in sp.load_certifications()}
        self.assertEqual(certs['pde']['out_dir'], 'certifications/pde_path_16')
        self.assertEqual(certs['pcd']['out_dir'], 'certifications/pcd_path_82')
        self.assertEqual(certs['pcd']['path_url'], 'https://partner.skills.google/paths/82')
        self.assertNotEqual(certs['pde']['out_dir'], certs['pcd']['out_dir'])


if __name__ == '__main__':
    unittest.main()
