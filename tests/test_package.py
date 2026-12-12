import csv
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugins/lehari-seo'
SKILLS = PLUGIN / 'skills'
OPPORTUNITIES = SKILLS / 'google-search-console/scripts/seo-opportunities.py'
REDIRECTS = SKILLS / 'domain-migration/scripts/verify-redirects.sh'
GRAPH = SKILLS / 'internal-linking/scripts/internal-link-graph.mjs'
PAGE_SIGNALS = SKILLS / 'seo-site-audit/scripts/page-signals.py'


class PackageTests(unittest.TestCase):
    def test_all_workflows_are_discoverable_and_have_references(self):
        inventory = json.loads((ROOT / 'docs/upstream-inventory.json').read_text())
        inherited = {row['skill'] for row in inventory['workflows']}
        added = {
            'lehari-seo', 'seo-offer-fit', 'seo-lead-funnel', 'seo-localization',
            'seo-site-audit', 'seo-structured-data', 'seo-sitemap-audit',
            'seo-performance', 'seo-local-search', 'seo-commerce', 'seo-drift',
            'seo-agent-readiness', 'seo-programmatic', 'seo-content-brief',
        }
        self.assertEqual(len(inherited), 32)
        found = {file.parent.name for file in SKILLS.glob('*/SKILL.md')}
        self.assertEqual(found, inherited | added)
        for name in found:
            with self.subTest(skill=name):
                path = SKILLS / name
                body = (path / 'SKILL.md').read_text()
                metadata = body.split('---', 2)[1]
                self.assertIn(f'\nname: {name}\n', metadata)
                self.assertIn('description:', metadata)
                ui = (path / 'agents/openai.yaml').read_text()
                self.assertIn(f'${name} ', ui)
                for rel in re.findall(r'\]\(((?:references|scripts)/[^)\s]+)\)', body):
                    self.assertTrue((path / rel).is_file(), rel)
                if name in inherited:
                    playbook = (path / 'references/playbook.md').read_text()
                    self.assertIn(inventory['revision'], playbook)
                self.assertIn(f'plugins/lehari-seo/skills/{name}/SKILL.md', (ROOT / 'README.md').read_text())

    def test_marketplace_points_at_matching_native_plugin(self):
        marketplace = json.loads((ROOT / '.agents/plugins/marketplace.json').read_text())
        self.assertEqual(marketplace['name'], 'lehari-tools')
        entry, = marketplace['plugins']
        self.assertEqual((ROOT / entry['source']['path']).resolve(), PLUGIN)
        self.assertEqual(entry['name'], 'lehari-seo')
        standard = json.loads((PLUGIN / 'plugin.json').read_text())
        legacy = json.loads((PLUGIN / '.codex-plugin/plugin.json').read_text())
        for key in ('name', 'version', 'license', 'skills'):
            self.assertEqual(standard[key], legacy[key])
        self.assertTrue((PLUGIN / standard['skills']).is_dir())
        self.assertEqual(legacy['interface'], standard['extensions']['com.openai']['interface'])
        self.assertIn('Ilias Ism', (ROOT / 'LICENSE').read_text())
        self.assertIn('agricidaniel', (ROOT / 'LICENSE').read_text())
        self.assertEqual((ROOT / 'LICENSE').read_bytes(), (PLUGIN / 'LICENSE').read_bytes())

    def test_project_agent_profiles_have_matching_portable_briefs(self):
        profiles = sorted((ROOT / '.codex/agents').glob('lehari-seo-*.toml'))
        portable = (SKILLS / 'seo-site-audit/references/audit-reviews.md').read_text()
        self.assertEqual(len(profiles), 6)
        for profile in profiles:
            with self.subTest(profile=profile.name):
                definition = tomllib.loads(profile.read_text())
                self.assertEqual(definition['name'], profile.stem)
                self.assertTrue(definition['description'].strip())
                prompt = definition['developer_instructions']
                self.assertIn('evidence ID', prompt)
                self.assertIn(prompt.split('\n\n', 1)[0], portable)
                self.assertIn(f'## {profile.stem}', portable)

    def test_page_signals_extracts_schema_and_detects_canonical_and_header_drift(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            page = root / 'capture.html'
            url = 'https://example.com/collections/lighting'
            page.write_text(
                '<title>Lighting &amp; Studio</title><h1>Studio <b>lighting</b></h1>'
                '<svg><title>Search</title><svg><title>Nested label</title></svg></svg>'
                '<template><h1>Example headline</h1><link rel="canonical" href="/outside"></template>'
                '<link rel="canonical" href="/collections/lighting">'
                '<link rel="alternate" hreflang="en" href="/collections/lighting">'
                '<link rel="alternate" hreflang="zh" href="/zh/lighting">'
                '<script type="application/ld+json">'
                '{"@context":{"itemListElement":{"@type":"@id"}},'
                '"@graph":[{"@type":"ItemList"},{"@type":["Thing","CollectionPage"]}]}'
                '</script><script type="application/ld+json">{broken}</script>'
            )
            args = [sys.executable, str(PAGE_SIGNALS), 'inspect', str(page),
                    '--url', url, '--status', '200']
            observed = subprocess.check_output([*args, '--no-x-robots-tag'], text=True)
            signals = json.loads(observed)
            self.assertEqual(signals['title'], ['Lighting & Studio'])
            self.assertEqual(signals['headings_h1'], ['Studio lighting'])
            self.assertEqual(signals['json_ld_types'], ['CollectionPage', 'ItemList', 'Thing'])
            self.assertEqual(signals['json_ld_errors'][0]['block'], 2)
            baseline = root / 'before.json'
            baseline.write_text(observed)
            now = root / 'after.json'
            page.write_text(page.read_text().replace('rel="canonical" href="/collections/lighting"',
                                                      'rel="canonical" href="/collections/furniture"')
                            .replace('<title>Search</title>', '<title>Find products</title>'))
            now.write_text(subprocess.check_output([*args, '--x-robots-tag', 'noindex'], text=True))
            result = subprocess.check_output([sys.executable, str(PAGE_SIGNALS), 'compare',
                                              str(baseline), str(now)], text=True)
            diff = json.loads(result)
            self.assertEqual([event['signal'] for event in diff['changes']], ['canonical', 'x_robots_tag'])
            self.assertEqual(diff['unavailable'], [])

    def test_page_signals_keeps_unobserved_response_separate_and_rejects_another_url(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            landing = root / 'page.html'
            landing.write_text('<title>Example page</title>')
            base = root / 'base.json'
            current = root / 'current.json'
            command = [sys.executable, str(PAGE_SIGNALS), 'inspect', str(landing), '--url']
            base.write_text(subprocess.check_output([*command, 'https://example.com/'], text=True))
            current.write_text(subprocess.check_output([*command, 'https://example.com/',
                                                        '--status', '200'], text=True))
            compare = [sys.executable, str(PAGE_SIGNALS), 'compare', str(base), str(current)]
            payload = json.loads(subprocess.check_output(compare, text=True))
            self.assertEqual(payload['changes'], [])
            self.assertEqual(payload['unavailable'], ['status', 'x_robots_tag'])
            current.write_text(subprocess.check_output([*command, 'https://example.com/other'], text=True))
            mismatch = subprocess.run(compare, text=True, capture_output=True)
            self.assertEqual(mismatch.returncode, 2)
            self.assertIn('URL must match', mismatch.stderr)

    def test_offline_search_console_opportunity_ranking(self):
        sample = ROOT / 'docs/examples/search-query-pages.csv'
        result = subprocess.run([sys.executable, str(OPPORTUNITIES), str(sample),
                                 '--target-ctr', '0.05'], check=True, capture_output=True, text=True)
        payload = json.loads(result.stdout)
        self.assertEqual(payload['matching_rows'], 2)
        self.assertEqual(payload['rows'][0]['hypothetical_additional_clicks'], 36)
        self.assertEqual(payload['rows'][1]['hypothetical_additional_clicks'], 6)

    def test_export_rejects_duplicate_dimensions(self):
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / 'duplicate.csv'
            source = ROOT / 'docs/examples/search-query-pages.csv'
            with source.open() as handle:
                row = next(csv.DictReader(handle))
            with path.open('w', newline='') as handle:
                writer = csv.DictWriter(handle, fieldnames=row.keys())
                writer.writeheader()
                writer.writerows([row, row])
            result = subprocess.run([sys.executable, str(OPPORTUNITIES), str(path),
                                     '--target-ctr', '0.05'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn('duplicate query-page pair', result.stderr)

    @unittest.skipUnless(shutil.which('node'), 'Node.js unavailable')
    def test_link_graph_uses_content_links_and_nav_separately(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            for name, value in {'app/pricing/page.tsx': 'export default function Page() { return null }',
                                'app/layout.tsx': '<a href="/pricing">Pricing</a>',
                                'content/guide.md': '[See pricing](/pricing)'}.items():
                file = root / name
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(value)
            result = subprocess.run(['node', str(GRAPH)], cwd=root, check=True,
                                    text=True, capture_output=True)
            pricing = next(row for row in json.loads(result.stdout)['pages'] if row['route'] == '/pricing')
            self.assertEqual(pricing['linkedFrom'], ['/guide'])
            self.assertTrue(pricing['inNavOrFooter'])

    @unittest.skipUnless(shutil.which('bash'), 'Bash unavailable')
    def test_redirects_verify_success_and_stop_unapproved_hops(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            curl = root / 'curl'
            curl.write_text('''#!/usr/bin/env bash
for last in "$@"; do :; done
case "$last" in
  https://old.example/valid) printf '301 https://new.example/valid\\n' ;;
  https://new.example/valid) printf '200 \\n' ;;
  https://old.example/temporary) printf '302 https://new.example/valid\\n' ;;
  https://old.example/cross) printf '301 https://third.example/valid\\n' ;;
  https://old.example/chain) printf '301 https://old.example/temporary\\n' ;;
  *) exit 80 ;;
esac
''')
            curl.chmod(0o755)
            config = dict(os.environ, PATH=f'{root}{os.pathsep}{os.environ.get("PATH", "")}',
                          HTTP_MAX_HOPS='1')
            file = root / 'redirect-map.csv'
            file.write_text('old_url,new_url\nhttps://old.example/valid,https://new.example/valid\n')
            passed = subprocess.run(['bash', str(REDIRECTS), str(file)], env=config,
                                    capture_output=True, text=True)
            self.assertEqual(passed.returncode, 0, passed.stderr)
            self.assertIn('1 passed, 0 failed', passed.stdout)
            file.write_text('old_url,new_url\n' + ''.join(
                f'https://old.example/{case},https://new.example/valid\n'
                for case in ('temporary', 'cross', 'chain')))
            rejected = subprocess.run(['bash', str(REDIRECTS), str(file)], env=config,
                                      capture_output=True, text=True)
            self.assertEqual(rejected.returncode, 1)
            self.assertIn('0 passed, 3 failed', rejected.stdout)


if __name__ == '__main__':
    unittest.main()
