"""从 render_pages 入口验证分组按类别展示。"""
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import daily_arxiv


def entries(key):
    return {key: f'|2026-01-01|Paper {key}|A等|[{key}](https://arxiv.org/pdf/{key})|无|测试摘要。|\n'}


class RenderPagesTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(folder.name)
        Path('docs').mkdir()
        topics = {'VLN': entries('2601.00001'), '重建': entries('2601.00002'),
                  '推理': entries('2601.00003'), '旧组': entries('2601.00004')}
        Path('docs/archive.json').write_text(json.dumps(topics), encoding='utf-8')
        topics.pop('旧组')
        for name in ('readme', 'web'):
            Path(f'docs/{name}.json').write_text(json.dumps(topics), encoding='utf-8')
        daily_arxiv.render_pages({
            'keywords': {'重建': {'category': '空间', 'query': 'q'}, '推理': {'category': '空间', 'query': 'q'},
                         'VLN': {'category': '导航', 'query': 'q'}},
            'publish_readme': True, 'publish_gitpage': True, 'publish_wechat': False,
            'json_readme_path': 'docs/readme.json', 'md_readme_path': 'README.md',
            'json_gitpage_path': 'docs/web.json', 'md_gitpage_path': 'docs/index.md'})

    def test_readme_lists_topics_under_their_category(self):
        text = Path('README.md').read_text(encoding='utf-8')
        rows = [re.sub(r'\[(.*?)\]\(.*?\)', r'\1', line) for line in text.splitlines() if '查看全部' in line and line[0] == '|']
        self.assertEqual(rows, ['| **空间** | 重建 | 1 篇 | 查看全部 1 篇 |', '| | 推理 | 1 篇 | 查看全部 1 篇 |',
                                '| **导航** | VLN | 1 篇 | 查看全部 1 篇 |'])
        self.assertEqual(re.findall(r'<h[12].*?>(.*?)</h[12]>', text), ['空间', '重建', '推理', '导航', 'VLN'])

    def test_archive_separates_categories_from_history(self):
        text = Path('docs/archive.md').read_text(encoding='utf-8')
        found = re.findall(r'^## (.*)$|</a>\[(.*?)\]', text, re.M)
        self.assertEqual([a or b for a, b in found],
                         ['当前订阅 · 空间', '重建', '推理', '当前订阅 · 导航', 'VLN', '历史分组', '旧组'])

    def test_library_receives_ordered_categories(self):
        page = Path('docs/index.html').read_text(encoding='utf-8')
        data = json.loads(re.search(r'id="data">(.*?)</script>', page, re.S).group(1))
        self.assertEqual(data['categories'], [['空间', ['重建', '推理']], ['导航', ['VLN']]])


if __name__ == '__main__':
    unittest.main()
