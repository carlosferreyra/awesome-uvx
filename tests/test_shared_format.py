"""Every awesome list must render the shared test case to the same table."""
import importlib.util
import json
from datetime import date
from pathlib import Path
import unittest
from unittest.mock import patch

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / 'tests/shared'


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f'scripts/{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SharedFormatTests(unittest.TestCase):
    def test_table_matches_the_other_lists(self):
        categories = json.loads((SHARED / 'fixture.json').read_text())['categories']
        page = load('readme').environment(ROOT / 'template').get_template('README.md.j2').render(
            categories=categories, total_tools=4)
        self.assertIn((SHARED / 'fixture.md').read_text(), page)

    def test_catalog_follows_the_shared_schema(self):
        schema = json.loads((SHARED / 'tools.schema.json').read_text())
        jsonschema.validate(json.loads((ROOT / 'tools.json').read_text()), schema)


class MetricsTests(unittest.TestCase):
    def setUp(self):
        self.metrics = load('metrics')

    def test_labels_change_after_their_limits(self):
        today = date(2026, 12, 23)
        for first, last, archived, expected in (
            ('2026-09-25', '2026-12-01', False, ['New']),
            ('2026-09-24', '2025-12-23', False, []),
            ('2020-01-01', '2025-12-22', True, ['Quiet', 'Archived']),
            (None, None, False, []),
        ):
            found = {'first_release': first} if first else {}
            self.assertEqual(self.metrics.labels(found, last, archived, today), expected)

    def test_download_outage_stops_early(self):
        with patch.object(self.metrics, 'get', return_value=None) as get:
            self.assertEqual(self.metrics.pypi_downloads(None, {str(n): str(n) for n in range(9)}), {})
        self.assertEqual(get.call_count, 3)

    def test_repository_comes_from_source_links_not_sponsor_links(self):
        self.assertEqual(self.metrics.find_repo('https://example.com', {
            'Funding': 'https://github.com/sponsors/someone',
            'Plugin': 'https://github.com/other/plugin',
            'Source Code': 'https://github.com/owner/tool.git',
        }), 'owner/tool')
        self.assertIsNone(self.metrics.find_repo('https://gitlab.com/owner/tool', {}))


if __name__ == '__main__':
    unittest.main()
