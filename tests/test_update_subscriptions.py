"""从 update_subscriptions 入口验证收录行为，只替换 arXiv 和 DeepSeek 两个外部服务。"""
import datetime
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import daily_arxiv

SUMMARY = '本文提出一种用于测试的导航方法，并说明它解决的主要问题。\n◆ 实验表明该方法在多个场景中有效。'


def paper(key, day):
    updated = datetime.datetime.fromisoformat(day).replace(tzinfo=datetime.timezone.utc)
    return SimpleNamespace(
        get_short_id=lambda: key + 'v1', updated=updated, title='Paper ' + key,
        summary='Abstract. https://github.com/example/' + key, authors=['A', 'B'])


class UpdateSubscriptionsTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.docs = Path(folder.name)
        self.feeds = {}       # 分组检索式 -> 论文列表或异常
        self.failing = set()  # DeepSeek 无法生成摘要的论文
        self.requested = []
        self.clock = 0
        self.seconds_per_summary = 0

    def config(self, *names, **extra):
        return {
            'keywords': {n: {} for n in names}, 'kv': {n: n for n in names}, 'max_results': 15,
            'md_gitpage_path': str(self.docs / 'index.md'),
            'json_readme_path': str(self.docs / 'recent.json'),
            'publish_readme': True, 'publish_gitpage': False, 'publish_wechat': False, **extra}

    def run_update(self, *names, **extra):
        def results(client, search):
            feed = self.feeds.get(search.query, [])
            if isinstance(feed, Exception):
                raise feed
            return iter(sorted(feed, key=lambda p: p.updated, reverse=True))

        def post(url, json=None, **kwargs):
            prompt = json['messages'][0]['content']
            key = prompt.split('标题: Paper ')[1].split('\n')[0]
            self.requested.append(key)
            self.clock += self.seconds_per_summary
            if key in self.failing:
                return SimpleNamespace(status_code=500, text='error')
            return SimpleNamespace(status_code=200, json=lambda: {'content': [{'type': 'text', 'text': SUMMARY}]})

        self.requested = []
        with mock.patch.object(daily_arxiv.arxiv.Client, 'results', results), \
                mock.patch.object(daily_arxiv.requests, 'post', post), \
                mock.patch.object(daily_arxiv, 'DEEPSEEK_API_KEY', 'test'), \
                mock.patch.object(daily_arxiv.time, 'monotonic', lambda: self.clock):
            daily_arxiv.update_subscriptions(self.config(*names, **extra))

    def saved(self, name):
        archive = json.loads((self.docs / 'archive.json').read_text(encoding='utf-8'))
        return set(archive.get(name, {}))

    def test_finished_group_survives_a_later_crash(self):
        self.feeds = {'A': [paper('2601.00001', '2026-01-01')], 'B': RuntimeError('crash')}
        with self.assertRaises(RuntimeError):
            self.run_update('A', 'B')
        self.assertEqual(self.saved('A'), {'2601.00001'})

    def test_failed_paper_is_skipped_and_retried_next_run(self):
        self.feeds = {'A': [paper('2601.00001', '2026-01-01'), paper('2601.00002', '2026-01-05'),
                            paper('2601.00003', '2026-01-09')]}
        self.failing = {'2601.00002'}
        self.run_update('A')
        self.assertEqual(self.saved('A'), {'2601.00001', '2601.00003'})

        self.failing = set()
        self.run_update('A')
        self.assertEqual(self.saved('A'), {'2601.00001', '2601.00002', '2601.00003'})
        self.assertEqual(self.requested, ['2601.00002'])

        self.run_update('A')
        self.assertEqual(self.requested, [])

    def test_summary_limit_spreads_backfill_over_runs(self):
        self.feeds = {'A': [paper(f'2601.0000{i}', f'2026-01-0{i}') for i in range(1, 6)]}
        self.run_update('A', max_summaries_per_run=2)
        self.assertEqual(self.saved('A'), {'2601.00001', '2601.00002'})
        self.run_update('A', max_summaries_per_run=2)
        self.assertEqual(self.requested, ['2601.00003', '2601.00004'])
        self.run_update('A', max_summaries_per_run=2)
        self.assertEqual(len(self.saved('A')), 5)

    def test_daily_papers_come_before_backfill(self):
        self.feeds = {'Daily': [paper('2601.00001', '2026-01-01')]}
        self.run_update('Daily')
        self.feeds['Daily'].append(paper('2601.00002', '2026-01-02'))
        self.feeds['New'] = [paper('2501.00001', '2025-01-01'), paper('2501.00002', '2025-01-02')]
        self.run_update('New', 'Daily', max_summaries_per_run=2)
        self.assertEqual(self.saved('Daily'), {'2601.00001', '2601.00002'})
        self.assertEqual(self.saved('New'), {'2501.00001'})

    def test_known_summaries_are_reused_after_the_limit(self):
        shared = paper('2601.00001', '2026-01-01')
        self.feeds = {'A': [shared], 'B': [shared]}
        self.run_update('A', 'B', max_summaries_per_run=1)
        self.assertEqual(self.requested, ['2601.00001'])
        self.assertEqual(self.saved('B'), {'2601.00001'})

    def test_time_limit_saves_progress_and_resumes(self):
        self.feeds = {'A': [paper(f'2601.0000{i}', f'2026-01-0{i}') for i in range(1, 4)]}
        self.seconds_per_summary = 60
        self.run_update('A', max_runtime_minutes=2)
        self.assertEqual(self.saved('A'), {'2601.00001', '2601.00002'})
        self.run_update('A', max_runtime_minutes=2)
        self.assertEqual(self.requested, ['2601.00003'])

    def test_summary_service_outage_stops_requests(self):
        self.feeds = {name: [paper(f'260{n}.0000{i}', f'2026-0{n}-0{i}') for i in range(1, 9)]
                      for n, name in enumerate(('A', 'B'), 1)}
        self.failing = {p.get_short_id()[:-2] for feed in self.feeds.values() for p in feed}
        self.run_update('A', 'B')
        self.assertEqual(len(set(self.requested)), 5)
        self.failing = set()
        self.run_update('A', 'B')
        self.assertEqual((len(self.saved('A')), len(self.saved('B'))), (8, 8))

    def test_repeatedly_failing_papers_do_not_block_other_groups(self):
        self.feeds = {'A': [paper(f'2601.0000{i}', f'2026-01-0{i}') for i in range(1, 8)],
                      'B': [paper('2602.00001', '2026-02-01')]}
        self.failing = {f'2601.0000{i}' for i in range(1, 8)}
        for _ in range(3):
            self.run_update('A', 'B')
        self.assertEqual(self.saved('B'), {'2602.00001'})

    def test_only_papers_about_the_topic_are_collected(self):
        def about(key, title, abstract):
            return SimpleNamespace(**{**vars(paper(key, '2026-01-01')), 'title': 'Paper ' + key + '\n' + title,
                                      'summary': abstract})
        self.feeds = {'A': [
            about('2601.00001', 'Humanoid Navigation', 'We walk. It works.'),
            about('2601.00002', 'Walking', 'Humanoid navigation is hard. We solve it.'),
            about('2601.00003', 'Walking', 'We study navigation. Our humanoid walks. The humanoid turns.'),
            about('2601.00004', 'Visual Navigation', 'We plan paths. We also test on a humanoid.'),
            about('2601.00005', 'Humanoid Hands', 'A humanoid grasps. The humanoid lifts.')]}
        self.run_update('A', keywords={'A': {'match': 'humanoid', 'require': 'navigat'}})
        self.assertEqual(self.saved('A'), {'2601.00001', '2601.00002', '2601.00003'})
        self.assertEqual(set(self.requested), self.saved('A'))


if __name__ == '__main__':
    unittest.main()
