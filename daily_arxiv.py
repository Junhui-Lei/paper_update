import os
import re
import json
import arxiv
import yaml
import logging
import argparse
import datetime
import requests
import time
import html
from pathlib import Path

logging.basicConfig(format='[%(asctime)s %(levelname)s] %(message)s',
                    datefmt='%m/%d/%Y %H:%M:%S',
                    level=logging.INFO)

base_url = "https://arxiv.paperswithcode.com/api/v0/papers/"
arxiv_url = "https://arxiv.org/"

# DeepSeek 的 Anthropic Messages 兼容接口
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "").strip()
DEEPSEEK_API_URL = "https://api.deepseek.com/anthropic/v1/messages"
DEEPSEEK_MODEL = "deepseek-flash"

# 存档和增量查询统一使用 arXiv 的最后更新时间（UTC）。
MIN_DATE = datetime.date(2025, 1, 1)

# 连续这么多篇新论文都无法生成摘要时，视为摘要服务故障，本次不再请求。
MAX_CONSECUTIVE_FAILURES = 5

def load_config(config_file: str) -> dict:
    '''
    config_file: 配置文件路径
    return: 配置字典
    '''
    def pretty_filters(**config) -> dict:
        keywords = {}
        for k, v in config['keywords'].items():
            if 'query' in v:
                keywords[k] = v['query']
                continue
            filters = v['filters']
            formatted = ' OR '.join(f'"{f}"' if ' ' in f else f for f in filters)
            keywords[k] = formatted
        return keywords
    
    with open(config_file, 'r') as f:
        config = yaml.load(f, Loader=yaml.FullLoader)
        config['kv'] = pretty_filters(**config)
        logging.info(f'加载配置: {config}')
    return config

def filter_old_papers(papers: dict) -> dict:
    """
    过滤掉旧论文的核心函数
    """
    filtered = {}
    count = 0
    for paper_id, paper_entry in papers.items():
        try:
            # 提取论文日期
            parts = paper_entry.split('|')
            if len(parts) > 1:
                date_str = parts[1].strip()
                
                if is_date_above_min(date_str):
                    filtered[paper_id] = paper_entry
                else:
                    count += 1
            else:
                # 格式错误时保留
                filtered[paper_id] = paper_entry
        except ValueError:
            # 日期解析错误时保留
            filtered[paper_id] = paper_entry
    
    if count > 0:
        logging.info(f"过滤掉 {count} 篇 {MIN_DATE} 前的旧论文")
    
    return filtered

def get_authors(authors, first_author=False):
    """优化作者显示格式"""
    if not first_author:
        return ", ".join(str(author) for author in authors)
    elif len(authors) > 1:
        return f"{str(authors[0])}等"
    return str(authors[0])

def get_paper_date(paper_entry: str) -> datetime.date:
    """从存储的论文条目中读取日期，无法解析时排到最后。"""
    parts = paper_entry.split('|')
    if len(parts) <= 1:
        return datetime.date.min

    date_str = parts[1].strip().replace('**', '')
    try:
        return datetime.date.fromisoformat(date_str)
    except ValueError:
        return datetime.date.min


def sort_papers(papers):
    """按论文日期降序排列，同日按 arXiv ID 降序稳定排列。"""
    return dict(sorted(
        papers.items(),
        key=lambda item: (get_paper_date(item[1]), item[0]),
        reverse=True,
    ))

def get_official_code_link(paper_id: str) -> str:
    """通过 paperswithcode API 获取论文官方代码链接"""
    try:
        response = requests.get(base_url + paper_id, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("official") and data["official"].get("url"):
                return data["official"]["url"]
    except Exception:
        pass
    return None

def get_paper_summary(title: str, abstract: str) -> str:
    """确保摘要永不空白的生成函数"""
    MAX_RETRIES = 3
    WAIT_TIMES = [1, 2, 3]  # 重试等待时间

    # 1. 检查API密钥是否有效
    if not DEEPSEEK_API_KEY:
        logging.warning("DEEPSEEK_API_KEY 未配置")
        return generate_fallback_summary(title, abstract)

    # 2. 构建提示词
    prompt = (
        "用5-6句话总结以下论文的核心贡献和创新点:\n"
        f"标题: {title}\n"
        f"摘要: {abstract[:2000]}\n"
        "要求:\n"
        "- 用中文回复\n"
        "- 不使用Markdown格式\n"
        "- 不超过400字\n"
        "- 第一行概括论文解决的问题和主要方法\n"
        "- 后续每行用'◆ '开头，分别写方法要点或主要实验结果\n"
    )

    # 3. 带重试机制的API请求
    logging.info(f"调用 DeepSeek API: {DEEPSEEK_API_URL}, model: {DEEPSEEK_MODEL}")
    for attempt in range(MAX_RETRIES):
        try:
            logging.info(f"DeepSeek API 请求中 (尝试 {attempt+1}/{MAX_RETRIES})")
            response = requests.post(
                DEEPSEEK_API_URL,
                headers={
                    "x-api-key": DEEPSEEK_API_KEY,
                    "anthropic-version": "2023-06-01",
                    "Content-Type": "application/json"
                },
                json={
                    "model": DEEPSEEK_MODEL,
                    "max_tokens": 2000,
                    "thinking": {"type": "disabled"},
                    "messages": [{"role": "user", "content": prompt}]
                },
                timeout=120
            )

            # 4. 检查响应状态
            if response.status_code != 200:
                logging.warning(f"DeepSeek API响应错误: {response.status_code} {response.text}")
                continue

            # 5. 解析API响应
            data = response.json()
            logging.info(f"DeepSeek API 响应: {str(data)[:500]}")
            content = data.get("content", [])
            if not content:
                logging.warning(f"DeepSeek API返回空内容, 完整响应: {data}")
                continue

            text = next((c.get("text", "") for c in content if c.get("type") == "text"), "").strip()
            if not text:
                logging.warning(f"DeepSeek API text字段为空, content: {content}")
                continue
            text = re.sub(r"\*\*|\#\#\#|\`", "", text)
            return text

        except requests.Timeout:
            logging.warning(f"DeepSeek API超时 (尝试 {attempt+1}/{MAX_RETRIES})")
            time.sleep(WAIT_TIMES[attempt])
        except Exception as e:
            logging.error(f"DeepSeek API错误: {type(e).__name__}: {str(e)}")

    # 6. 所有重试失败后生成备用摘要
    logging.error(f"DeepSeek API 所有重试均失败，使用备用摘要: {title}")
    return generate_fallback_summary(title, abstract)

def generate_fallback_summary(title: str, abstract: str) -> str:
    """API调用失败时的备用摘要"""
    return "◆ 中文摘要生成失败，请检查 API 配置后重新运行"

def is_summary_complete(summary: str) -> bool:
    """检测摘要是否完整生成（未被截断）"""
    if not summary:
        return False
    summary = summary.strip()
    # 包含不完整标记
    if "[摘要不完整，待更新]" in summary:
        return False
    # 过短的摘要视为不完整
    if len(summary) < 30:
        return False
    # 正常摘要应以标点结尾
    valid_endings = ('。', '！', '？', '.', '!', '?', '）', ')', '"', '"')
    if not summary.endswith(valid_endings):
        return False
    return True

def fetch_arxiv_results(client, query, since):
    """按更新时间翻页，包含上次收录日期当天的所有记录。"""
    search = arxiv.Search(
        query=query, max_results=None,
        sort_by=arxiv.SortCriterion.LastUpdatedDate,
        sort_order=arxiv.SortOrder.Descending,
    )
    for result in client.results(search):
        if result.updated.date() < since:
            break
        yield result


def is_on_topic(title, abstract, settings):
    """arXiv 按词根匹配，顺带提到也算命中，这里用原文确认论文确实属于该分组。

    match 须出现在标题或摘要首句，或在摘要中至少出现 mentions 次（默认 2）。
    require 是另需满足的背景条件，出现一次即可。
    """
    pattern, context = settings.get('match'), settings.get('require')
    if not pattern:
        return True
    if context and not re.search(context, f'{title} {abstract}', re.I):
        return False
    opening = re.split(r'(?<=[.!?])\s', abstract, maxsplit=1)[0]
    if re.search(pattern, title, re.I) or re.search(pattern, opening, re.I):
        return True
    return sum(1 for _ in re.finditer(pattern, abstract, re.I)) >= settings.get('mentions', 2)


def code_from_abstract(abstract):
    match = re.search(
        r'(?<![.\w])(?:https?://)?(?:github\.com|[a-zA-Z0-9-]+\.github\.io)/[^\s)\]}>]*',
        abstract
    )
    if match:
        url = match.group(0).rstrip('.,;:')
        return url if url.startswith('http') else 'https://' + url
    return ''


def paper_entry(paper_id, date, title, authors, summary, code):
    pdf = f'[{paper_id}]({arxiv_url}pdf/{paper_id})'
    code_link = f'[代码]({code})' if code else '无'
    fields = (str(date), title, authors, pdf, code_link, summary)
    return '|' + '|'.join(value.replace('|', '｜') for value in fields) + '|\n'


def has_chinese_summary(summary):
    return (bool(re.search('[一-鿿]', summary)) and '摘要生成失败' not in summary
            and '摘要不完整' not in summary and summary != '无')


def paper_cache(archive):
    """同一 arXiv ID 在不同分组间共享已有摘要和代码链接。"""
    summaries, codes = {}, {}
    for entries in archive.values():
        for key, entry in entries.items():
            paper = parse_paper(key, entry)
            if not paper:
                continue
            if has_chinese_summary(paper['summary']):
                summaries.setdefault(key, paper['summary'])
            if paper['code']:
                codes.setdefault(key, paper['code'])
    return summaries, codes


def update_subscriptions(config):
    """逐组收录并保存。达到摘要数量或运行时间上限后停止，下次从断点继续。"""
    deadline = time.monotonic() + config.get('max_runtime_minutes', float('inf')) * 60
    remaining = config.get('max_summaries_per_run', float('inf'))
    failures = 0
    docs = Path(config['md_gitpage_path']).parent
    path = docs / 'archive.json'
    archive = json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}
    summaries, codes = paper_cache(archive)
    # 摘要生成失败的论文及其日期，下次从最早的一篇起重新获取。
    pending_path = docs / 'pending.json'
    pending = json.loads(pending_path.read_text(encoding='utf-8')) if pending_path.exists() else {}
    client = arxiv.Client(page_size=100, delay_seconds=4, num_retries=3)

    def latest(name):
        return max((get_paper_date(row) for row in archive.get(name, {}).values()), default=MIN_DATE)

    # 先更新已跟上进度的分组，避免回填新分组时耽误每日论文。
    for name in sorted(config['kv'], key=latest, reverse=True):
        if time.monotonic() >= deadline:
            logging.warning('已到运行时限，其余分组下次继续')
            break
        query = config['kv'][name]
        entries = archive.setdefault(name, {})
        since = latest(name)
        since = min([since, *map(datetime.date.fromisoformat, pending.get(name, {}).values())])
        try:
            results = list(fetch_arxiv_results(client, query, max(MIN_DATE, since)))
        except (arxiv.ArxivError, requests.RequestException) as exc:
            logging.error('%s 获取失败: %s', name, exc)
            continue
        results = [r for r in results
                   if is_on_topic(r.title, ' '.join(r.summary.split()), config['keywords'][name])]
        fetched = {result.get_short_id().split('v')[0] for result in results}
        # 已不在检索结果中的论文无需再补。
        waiting = {key: day for key, day in pending.get(name, {}).items() if key in fetched}
        # 从旧到新写入，下次从最后成功收录的日期继续。上次失败的论文放到最后重试。
        retries = set(waiting)
        queue = sorted(reversed(results), key=lambda r: r.get_short_id().split('v')[0] in retries)
        for result in queue:
            if time.monotonic() >= deadline:
                break
            identifier = result.get_short_id()
            key = identifier.split('v')[0]
            date = result.updated.date()
            if key in entries and get_paper_date(entries[key]) == date and key in summaries:
                continue
            abstract = ' '.join(result.summary.split())
            if key not in summaries:
                if remaining <= 0 or failures >= MAX_CONSECUTIVE_FAILURES:
                    logging.warning('%s 停在 %s：%s，下次继续', name, date,
                                    '已达本次摘要数量上限' if remaining <= 0 else '摘要服务连续失败')
                    break
                remaining -= 1
                summary = get_paper_summary(result.title, abstract)
                if not has_chinese_summary(summary) or not is_summary_complete(summary):
                    logging.error('%s 未取得 %s 的完整中文摘要，先跳过，下次重试', name, key)
                    waiting[key] = str(date)
                    if key not in retries:
                        failures += 1
                    continue
                failures = 0
                summaries[key] = summary
            if key not in codes:
                codes[key] = code_from_abstract(abstract) or get_official_code_link(identifier)
            entries[key] = paper_entry(key, date, result.title, get_authors(result.authors, True),
                                       summaries[key], codes[key])
            waiting.pop(key, None)
        logging.info('%s 累计 %d 篇', name, len(entries))
        pending[name] = waiting
        write_json(pending_path, {group: papers for group, papers in pending.items() if papers})
        save_paper_lists(config, archive)


def update_paper_links(filename):
    """更新JSON文件中的代码链接并应用过滤"""
    def parse_arxiv_string(s):
        parts = s.split("|")
        if len(parts) < 7:
            return None, None, None, None, None, None
        
        date = parts[1].strip()
        title = parts[2].strip()
        authors = parts[3].strip()
        # 提取arxiv_id
        arxiv_match = re.search(r'$$(.*?)$$', parts[4])
        arxiv_id = arxiv_match.group(1) if arxiv_match else ""
        code = parts[5].strip()
        summary = parts[6].strip()
        
        return date, title, authors, arxiv_id, code, summary

    with open(filename, "r") as f:
        content = f.read()
        data = json.loads(content) if content else {}

    # 应用全局过滤
    for topic in list(data.keys()):
        data[topic] = filter_old_papers(data[topic])
        # 删除空主题
        if not data[topic]:
            del data[topic]
            logging.info(f"删除空主题: {topic}")

    updated_data = data.copy()

    for keyword, papers in data.items():
        logging.info(f'更新关键词: {keyword}')
        for paper_id, content_str in papers.items():
            try:
                date, title, author, arxiv_id, code, summary = parse_arxiv_string(content_str)
                if not arxiv_id:
                    continue
                
                # 如果代码列为"无"或为空，尝试更新
                if code in ["无", "null", ""]:
                    try:
                        # 尝试paperswithcode
                        code_url = base_url + arxiv_id
                        response = requests.get(code_url, timeout=10)
                        if response.status_code == 200:
                            result = response.json()
                            if result.get("official") and result["official"].get("url"):
                                new_code = f"[代码]({result['official']['url']})"
                                
                                # 更新内容但保留摘要
                                new_content = f"|{date}|{title}|{author}|[{arxiv_id}](http://arxiv.org/pdf/{arxiv_id})|{new_code}|{summary}|\n"
                                updated_data[keyword][paper_id] = new_content
                                logging.info(f'为 {arxiv_id} 更新代码链接')
                                continue
                        
                        # 尝试 paperswithcode 补充搜索
                        gh_link = get_official_code_link(arxiv_id)
                        if gh_link:
                            new_code = f"[代码]({gh_link})"
                            new_content = f"|{date}|{title}|{author}|[{arxiv_id}](http://arxiv.org/pdf/{arxiv_id})|{new_code}|{summary}|\n"
                            updated_data[keyword][paper_id] = new_content
                            logging.info(f'为 {arxiv_id} 补充代码链接')
                    except Exception as e:
                        logging.error(f"更新代码链接时出错: {str(e)}")
            except Exception as e:
                logging.error(f"解析论文条目时出错: {str(e)}")
    
    # 保存更新后的数据，并保持每个分类按日期排列。
    updated_data = {
        topic: sort_papers(papers)
        for topic, papers in updated_data.items()
    }
    with open(filename, "w") as f:
        json.dump(updated_data, f, indent=2)

def write_json(path, data):
    """先写临时文件再替换，运行中途被终止也不会留下损坏的存档。"""
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')
    temporary.replace(path)


def save_paper_lists(config, archive):
    """完整归档覆盖全部分组，首页只截取当前订阅的前 N 篇。"""
    docs = Path(config['md_gitpage_path']).parent
    ordered = {name: sort_papers(entries) for name, entries in archive.items()}
    recent = {
        name: dict(list(ordered[name].items())[:config['max_results']])
        for name in config['keywords'] if ordered.get(name)
    }
    write_json(docs / 'archive.json', ordered)
    for target in ('readme', 'gitpage', 'wechat'):
        if config[f'publish_{target}']:
            Path(config[f'json_{target}_path']).write_text(json.dumps(recent, indent=2), encoding='utf-8')


def format_summary_html(summary: str) -> str:
    if "◆" in summary:
        lines = summary.replace("◆", "\n◆").splitlines()
    else:
        overview, *points = re.split(r"(?<=[。！？])\s*(?=\S)", summary)
        lines = [overview, *(f"◆ {point}" for point in points)]
    return "<br>\n".join(html.escape(line.strip()) for line in lines if line.strip())


def topic_slug(topic):
    return re.sub(r'\W+', '-', topic.lower())


def parse_paper(paper_id, entry):
    parts = entry.strip().rstrip('|').split('|', 6)
    if len(parts) < 7:
        return None
    _, date, title, author, pdf, code, summary = (part.strip() for part in parts)

    def link(value):
        match = re.search(r'\((https?://[^)]+)\)', value)
        if match:
            return match.group(1)
        return value if value.startswith(('http://', 'https://')) else ''

    return {
        'id': paper_id, 'date': date.replace('**', ''), 'title': title, 'author': author,
        'pdf': link(pdf).replace('http://arxiv.org/', 'https://arxiv.org/'),
        'code': link(code), 'summary': '' if summary in ('无', 'null') else summary,
    }


def read_topics(filename):
    try:
        data = json.loads(Path(filename).read_text(encoding='utf-8'))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    topics = {}
    for topic, entries in data.items():
        papers = [parse_paper(key, entry) for key, entry in sort_papers(entries).items()]
        topics[topic] = [paper for paper in papers if paper]
    return {topic: papers for topic, papers in topics.items() if papers}


def write_paper_table(f, papers, summary_page=None, expanded=False):
    f.write('<table>\n<thead><tr><th>日期</th><th>论文</th></tr></thead>\n<tbody>\n')
    for paper in papers:
        title = html.escape(paper['title'])
        if paper['pdf']:
            title = f'<a href="{html.escape(paper["pdf"])}">{title}</a>'
        if paper['code']:
            title += f' · <a href="{html.escape(paper["code"])}">代码</a>'
        date = paper['date'].replace('-', '.')
        f.write(f'<tr><td>{date}</td><td>{title}')
        if summary_page:
            f.write(f' · <a href="./{summary_page}#p-{paper["id"]}">摘要</a>')
        elif expanded:
            f.write(f'<p>{format_summary_html(paper["summary"])}</p>')
        elif paper['summary']:
            f.write('<details><summary>摘要</summary>')
            f.write(format_summary_html(paper['summary']))
            f.write('</details>')
        f.write('</td></tr>\n')
    f.write('</tbody>\n</table>\n\n')


def write_abstract_toggle(f, label, papers):
    f.write(f'<details>\n<summary><strong>{label}</strong> · {len(papers)} 篇</summary>\n\n')
    write_paper_table(f, papers, expanded=True)
    f.write('</details>\n\n')


def write_group_overviews(f, slug, papers):
    """超长分组在 GitHub 上保留所有论文的首段和对应全文入口。"""
    f.write(f'<details>\n<summary><strong>展开本组摘要</strong> · {len(papers)} 篇首段</summary>\n\n')
    for paper in papers:
        month = paper['date'][:7]
        link = f'./{slug}/{month}.md#p-{paper["id"]}'
        overview = re.split(r'◆|\n', paper['summary'].lstrip('◆ \n'))[0]
        f.write(f'<p><a href="{link}">{paper["id"]}</a> · {html.escape(overview)}</p>\n')
    f.write('\n</details>\n\n')


def write_summary_page(folder, name, months, filename):
    slug = topic_slug(name)
    path = folder / slug / filename
    path.parent.mkdir(exist_ok=True)
    with path.open('w', encoding='utf-8') as f:
        f.write(f'# {name} · 论文摘要\n\n[← 返回分组](../{slug}.md)\n')
        for month, entries in months.items():
            f.write(f'\n<a name="m-{month}"></a>\n')
            f.write(f'<details open>\n<summary><strong>{month} · 展开或收起本月摘要</strong> · {len(entries)} 篇</summary>\n\n')
            for paper in entries:
                f.write(f'<a name="p-{paper["id"]}"></a>\n')
                f.write(f'<h2>{html.escape(paper["title"])}</h2>\n\n')
                f.write(f'{paper["date"]} · [PDF]({paper["pdf"]})')
                if paper['code']:
                    f.write(f' · [代码]({paper["code"]})')
                f.write(f'\n\n<p>{format_summary_html(paper["summary"])}</p>\n\n')
            f.write(f'</details>\n\n[← 返回本月目录](../{slug}.md#m-{month})\n')
    return path.relative_to(folder)


def topic_categories(keywords):
    """按配置顺序返回 {类别: [分组]}。"""
    categories = {}
    for name, settings in keywords.items():
        categories.setdefault(settings.get('category', '其他'), []).append(name)
    return categories


def json_to_md(filename, md_filename, categories,
               task='',
               to_web=False,
               use_title=True,
               use_tc=True,
               show_badge=True,
               use_b2t=True,
               archive=None):
    """首页展示近期论文，每个分组链接到未裁剪的完整列表。"""
    today = datetime.date.today().strftime('%Y.%m.%d')
    stored = read_topics(filename)
    topics, first_in_category = {}, {}
    for category, names in categories.items():
        for name in names:
            recent = [p for p in stored.get(name, []) if is_date_above_min(p['date'])]
            if recent:
                if category not in first_in_category.values():
                    first_in_category[name] = category
                topics[name] = recent
    if archive is None:
        archive = read_topics(Path(filename).with_name('archive.json'))
    docs = '.' if to_web or Path(md_filename).parent == Path(filename).parent else './docs'
    with open(md_filename, "w", encoding="utf-8") as f:
        f.write(f'![计算机视觉论文速递 · arXiv Daily]({docs}/banner.svg)\n\n')
        f.write(f'更新于 {today} · [全部分组]({docs}/archive.md) · '
                f'[离线网页版]({docs}/index.html) · [使用说明]({docs}/README.md#浏览论文)\n\n')
        if use_tc:
            f.write('| 类别 | 论文分组 | 本页速览 | 完整收录 |\n| --- | --- | ---: | ---: |\n')
            for topic, papers in topics.items():
                slug = topic_slug(topic)
                count = len(archive.get(topic, []))
                full = f'[查看全部 {count} 篇]({docs}/topics/{slug}.md)' if count else '—'
                category = f' **{first_in_category[topic]}**' if topic in first_in_category else ''
                f.write(f'|{category} | {topic} | [{len(papers)} 篇](#{slug}) | {full} |\n')
            f.write('\n')

        if topics:
            count = sum(map(len, topics.values()))
            f.write(f'<details>\n<summary><strong>展开全部摘要</strong> · 本页 {count} 篇</summary>\n\n')
            for topic, papers in topics.items():
                f.write(f'<p><strong>{html.escape(topic)}</strong></p>\n\n')
                write_paper_table(f, papers, expanded=True)
            f.write('</details>\n\n')

        for topic, papers in topics.items():
            slug = topic_slug(topic)
            if topic in first_in_category:
                f.write(f'<h1>{html.escape(first_in_category[topic])}</h1>\n\n')
            f.write(f'<h2 id="{slug}">{html.escape(topic)}</h2>\n\n')
            if topic in archive:
                f.write(f'[查看全部 {len(archive[topic])} 篇 →]({docs}/topics/{slug}.md)\n\n')
            write_abstract_toggle(f, '展开本组摘要', papers)
            write_paper_table(f, papers)
            if use_b2t:
                f.write('[↑ 返回顶部](#top)\n\n')
        f.write(f'## 归档\n\n[浏览全部分组及历史论文]({docs}/archive.md)\n\n')
        f.write('---\n> 本列表自动生成\n')
    logging.info(f"{task} 已完成，保存到 {md_filename}")


def archive_to_md(archive_json_path, archive_md_path, categories):
    """每组一个独立文件，保留历史分组和按月导航。"""
    topics = read_topics(archive_json_path)
    if not topics:
        return {}
    folder = Path(archive_md_path).parent / 'topics'
    folder.mkdir(exist_ok=True)
    sections = [(f'当前订阅 · {category}', [name for name in names if name in topics])
                for category, names in categories.items()]
    active = {name for _, names in sections for name in names}
    sections.append(('历史分组', [name for name in topics if name not in active]))
    with open(archive_md_path, 'w', encoding='utf-8') as f:
        f.write('# 论文归档\n\n')
        f.write(f'[← 近期论文](./index.md) · 共 {len(topics)} 个分组\n\n')
        f.write(f'当前订阅按 arXiv 最后更新时间收录，起始日为 {MIN_DATE}。同一篇论文可以属于多个分组。\n')
        for heading, names in sections:
            if not names:
                continue
            f.write('\n')
            if active:
                f.write(f'## {heading}\n\n')
            f.write('| 论文分组 | 收录篇数 | 日期范围 |\n| --- | ---: | --- |\n')
            for name in names:
                papers = topics[name]
                slug = topic_slug(name)
                f.write(f'| <a name="{slug}"></a>[{name}](./topics/{slug}.md) | {len(papers)} '
                        f'| {papers[-1]["date"]} 至 {papers[0]["date"]} |\n')

    for name, papers in topics.items():
        months = {}
        for paper in papers:
            months.setdefault(paper['date'][:7], []).append(paper)
        slug = topic_slug(name)
        with (folder / f'{slug}.md').open('w', encoding='utf-8') as f:
            f.write(f'# {name}\n\n[← 全部分组](../archive.md) · 共 **{len(papers)}** 篇\n\n')
            # 同一页保留整组、月份和逐篇入口，长列表的月摘要另页展示。
            summary_page = None
            if len(papers) > 800:
                write_group_overviews(f, slug, papers)
            else:
                write_abstract_toggle(f, '展开本组摘要', papers)
                if len(papers) > 270:
                    summary_page = write_summary_page(folder, name, months, '摘要.md')
            if len(months) > 1:
                f.write(' · '.join(f'[{month}](#m-{month})' for month in months) + '\n')
            for month, entries in months.items():
                f.write(f'\n<h2 id="m-{month}">{month} · {len(entries)} 篇</h2>\n\n')
                if len(papers) > 800:
                    summary_page = write_summary_page(folder, name, {month: entries}, f'{month}.md')
                if summary_page:
                    f.write(f'[展开本月摘要 · {len(entries)} 篇](./{summary_page}#m-{month})\n\n')
                else:
                    write_abstract_toggle(f, '展开本月摘要', entries)
                write_paper_table(f, entries, summary_page)
                f.write('[↑ 返回顶部](#top)\n')
    return topics


def build_library(topics, categories, repos_path, output):
    """将网页和数据打包为可直接离线打开的单个 HTML 文件。"""
    web = Path(__file__).parent / 'web'
    template = (web / 'index.html').read_text(encoding='utf-8')
    repos = {}
    if repos_path and Path(repos_path).exists():
        repos = json.loads(Path(repos_path).read_text(encoding='utf-8'))
    data = {
        'categories': list(categories.items()),
        'slugs': {name: topic_slug(name) for name in topics},
        'topics': topics,
        'labs': repos,
    }
    payload = json.dumps(data, ensure_ascii=False, indent=1).replace('<', r'\u003c')
    page = (template.replace('/* styles */', (web / 'library.css').read_text(encoding='utf-8'))
            .replace('/* script */', (web / 'library.js').read_text(encoding='utf-8'))
            .replace('/* data */', payload))
    Path(output).write_text(page, encoding='utf-8')


GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")

def fetch_github_repos(org: str) -> list:
    """获取 GitHub 组织近十年的非 fork 仓库"""
    repos = []
    page = 1
    cutoff = datetime.date.today().year - 10
    headers = {"Accept": "application/vnd.github.v3+json"}
    if GITHUB_TOKEN:
        headers["Authorization"] = f"token {GITHUB_TOKEN}"

    while True:
        url = f"https://api.github.com/orgs/{org}/repos"
        params = {"per_page": 100, "page": page, "type": "public"}
        try:
            resp = requests.get(url, headers=headers, params=params, timeout=30)
            if resp.status_code != 200:
                logging.error(f"GitHub API 错误 ({org}): {resp.status_code} {resp.text[:200]}")
                break
            data = resp.json()
            if not data:
                break
            for r in data:
                if r.get("fork"):
                    continue
                created_year = int(r["created_at"][:4])
                if created_year < cutoff:
                    continue
                if r["stargazers_count"] < 100:
                    continue
                repos.append({
                    "name": r["name"],
                    "url": r["html_url"],
                    "stars": r["stargazers_count"],
                    "description": r.get("description") or "",
                    "created_at": r["created_at"][:10],
                })
            page += 1
        except Exception as e:
            logging.error(f"获取 {org} 仓库失败: {e}")
            break

    repos.sort(key=lambda x: x["stars"], reverse=True)
    logging.info(f"获取 {org} 仓库 {len(repos)} 个")
    return repos


def get_repo_chinese_desc(name: str, desc: str) -> str:
    """用 DeepSeek 生成50字中文功能介绍"""
    if not DEEPSEEK_API_KEY or not desc:
        return desc[:50] if desc else name

    prompt = (
        f"用中文一句话介绍以下 GitHub 项目的功能，不超过50字，不要使用 Markdown 格式：\n"
        f"项目名: {name}\n"
        f"英文描述: {desc}\n"
    )
    try:
        resp = requests.post(
            DEEPSEEK_API_URL,
            headers={
                "x-api-key": DEEPSEEK_API_KEY,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json"
            },
            json={
                "model": DEEPSEEK_MODEL,
                "max_tokens": 200,
                "thinking": {"type": "disabled"},
                "messages": [{"role": "user", "content": prompt}]
            },
            timeout=30
        )
        if resp.status_code == 200:
            data = resp.json()
            text = next((c.get("text", "") for c in data.get("content", []) if c.get("type") == "text"), "").strip()
            if text:
                return text[:80]
    except Exception as e:
        logging.warning(f"生成仓库描述失败 ({name}): {e}")

    return desc[:50] if desc else name


def update_github_repos(orgs: list, json_path: str):
    """增量更新 GitHub 仓库数据库，仅对新仓库生成中文描述"""
    # 加载现有数据
    existing = {}
    try:
        with open(json_path, "r") as f:
            existing = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        pass

    updated = False
    for org in orgs:
        repos = fetch_github_repos(org)
        if not repos:
            continue

        org_data = existing.get(org, {})
        for repo in repos:
            name = repo["name"]
            if name in org_data:
                # 更新 star 数
                if org_data[name].get("stars") != repo["stars"]:
                    org_data[name]["stars"] = repo["stars"]
                    updated = True
            else:
                # 新仓库：生成中文描述
                logging.info(f"新仓库: {org}/{name}")
                repo["chinese_desc"] = get_repo_chinese_desc(name, repo["description"])
                org_data[name] = repo
                updated = True

        existing[org] = org_data

    if updated:
        with open(json_path, "w") as f:
            json.dump(existing, f, indent=2, ensure_ascii=False)
        logging.info(f"GitHub 仓库数据已更新: {json_path}")
    else:
        logging.info("GitHub 仓库数据无变化")

    return updated


def append_github_repos_to_md(md_path: str, json_path: str):
    """将 GitHub 仓库表格追加到 README.md 页脚之前"""
    try:
        with open(json_path, "r") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return

    if not data:
        return

    # 读取现有 README
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 生成仓库表格 HTML
    org_names = {"hku-mars": "HKU-MARS (港大火星实验室)", "ethz-asl": "ETH-ASL (苏黎世自主系统实验室)"}
    repos_md = "\n<h2>GitHub 实验室仓库监控</h2>\n\n"

    for org, repos in data.items():
        display_name = org_names.get(org, org)
        repos_md += f"<details><summary>{display_name} · {len(repos)} 个项目</summary>\n\n"
        repos_md += '<div class="table-container">\n<table>\n'
        repos_md += "<thead><tr><th>项目</th><th>Stars</th><th>简介</th></tr></thead>\n<tbody>\n"

        sorted_repos = sorted(repos.values(), key=lambda x: x.get("stars", 0), reverse=True)
        for r in sorted_repos:
            name = html.escape(r["name"])
            url = r["url"]
            stars = r.get("stars", 0)
            desc = html.escape(r.get("chinese_desc", r.get("description", ""))[:80])
            repos_md += f"<tr><td><a href='{url}'>{name}</a></td><td>{stars}</td><td>{desc}</td></tr>\n"

        repos_md += "</tbody>\n</table>\n</div>\n</details>\n\n"

    # 插入到页脚 --- 之前
    if "---\n> 本列表自动生成" in content:
        content = content.replace("---\n> 本列表自动生成", repos_md + "---\n> 本列表自动生成")
    else:
        content += repos_md

    with open(md_path, "w", encoding="utf-8") as f:
        f.write(content)

    logging.info(f"GitHub 仓库表格已追加到 {md_path}")


def demo(**config):
    if config['update_paper_links']:
        for target in ('readme', 'gitpage', 'wechat'):
            if config[f'publish_{target}']:
                update_paper_links(config[f'json_{target}_path'])
    else:
        update_subscriptions(config)

    if config.get('github_orgs'):
        logging.info("开始更新 GitHub 实验室仓库")
        update_github_repos(config['github_orgs'], config.get('github_repos_json_path', './docs/github-repos.json'))

    render_pages(config)


def render_pages(config):
    """从同一份本地归档生成目录、分组页面和离线论文库。"""
    categories = topic_categories(config['keywords'])
    docs = Path(config.get('md_gitpage_path', 'docs/index.md')).parent
    topics = archive_to_md(docs / 'archive.json', docs / 'archive.md', categories)
    repos = config.get('github_repos_json_path', docs / 'github-repos.json') if config.get('github_orgs') else None

    for target in ('readme', 'gitpage', 'wechat'):
        if not config[f'publish_{target}']:
            continue
        md_file = config[f'md_{target}_path']
        json_to_md(config[f'json_{target}_path'], md_file, categories, task='更新论文列表',
                   to_web=target == 'gitpage', use_b2t=target != 'gitpage', archive=topics)
        if repos and target != 'wechat':
            append_github_repos_to_md(md_file, repos)

    if config['publish_gitpage'] and topics:
        build_library(topics, categories, repos, Path(config['md_gitpage_path']).with_suffix('.html'))


def is_date_above_min(date_str: str) -> bool:
    return datetime.date.fromisoformat(date_str.replace('**', '')) >= MIN_DATE


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--config_path', type=str, default='config.yaml',
                       help='配置文件路径')
    parser.add_argument('--update_paper_links', action='store_true',
                       help='是否更新论文链接')
    args = parser.parse_args()
    
    # 设置日志级别
    logging.getLogger().setLevel(logging.INFO)
    logging.info(f"启动论文速递更新 (过滤日期: {MIN_DATE})")
    
    # 加载配置并运行
    config = load_config(args.config_path)
    config['update_paper_links'] = args.update_paper_links
    demo(**config)
    
    logging.info("更新完成")
