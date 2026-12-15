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
import feedparser
import random
from pathlib import Path

logging.basicConfig(format='[%(asctime)s %(levelname)s] %(message)s',
                    datefmt='%m/%d/%Y %H:%M:%S',
                    level=logging.INFO)

base_url = "https://arxiv.paperswithcode.com/api/v0/papers/"
arxiv_url = "http://arxiv.org/"

# DeepSeek 的 Anthropic Messages 兼容接口
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "").strip()
DEEPSEEK_API_URL = "https://api.deepseek.com/anthropic/v1/messages"
DEEPSEEK_MODEL = "deepseek-flash"

# 全局过滤日期 - 修改这里调整过滤条件
MIN_DATE = datetime.date(2026, 5, 1)
MIN_YEAR = 2026
MIN_MONTH = 5
MIN_DAY = 1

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

def fetch_arxiv_results(query, max_results=10):
    """修复参数错误并增强网络稳定性"""
    max_retries = 5
    for attempt in range(max_retries):
        try:
            # 修正参数名：使用正确的num_retries
            client = arxiv.Client(num_retries=3, page_size=20, delay_seconds=5)
            search = arxiv.Search(
                query=query,
                max_results=max_results,
                sort_by=arxiv.SortCriterion.SubmittedDate
            )
            return list(client.results(search))
        except Exception as e:
            logging.warning(f"arXiv API请求失败 (尝试 {attempt+1}/{max_retries}): {e}")
            if attempt < max_retries - 1:
                wait_time = (3 ** attempt) + random.uniform(1, 3)
                logging.info(f"等待 {wait_time:.1f} 秒后重试...")
                time.sleep(wait_time)
    
    # 如果所有重试都失败，尝试直接API调用
    logging.warning("arxiv.py库请求失败，尝试直接调用arXiv API")
    try:
        url = "https://export.arxiv.org/api/query"  # 官方备用入口
        params = {
            "search_query": query,
            "start": 0,
            "max_results": min(max_results, 20),
            "sortBy": "submittedDate",
            "sortOrder": "descending"
        }
        response = requests.get(url, params=params, timeout=15)  # 关键超时设置
        response.raise_for_status()
        feed = feedparser.parse(response.content)
        
        results = []
        for entry in feed.entries:
            # 解析arXiv返回的Atom格式数据
            result = arxiv.Result(
                entry_id=entry.id,
                updated=datetime.datetime.strptime(entry.updated, "%Y-%m-%dT%H:%M:%SZ"),
                published=datetime.datetime.strptime(entry.published, "%Y-%m-%dT%H:%M:%SZ"),
                title=entry.title,
                authors=[arxiv.Author(name=a.name) for a in entry.authors],
                summary=entry.summary,
                comment=entry.get("arxiv_comment", ""),
                journal_ref=entry.get("arxiv_journal_ref", ""),
                doi=entry.get("arxiv_doi", ""),
                primary_category=entry.get("arxiv_primary_category", {}).get("term", ""),
                categories=[t.term for t in entry.tags if t.scheme == "http://arxiv.org/schemas/atom"],
                links=[arxiv.Link(href=l.href, title=l.title, rel=l.rel) for l in entry.links],
                pdf_url=next((l.href for l in entry.links if l.title == "pdf"), None)
            )
            results.append(result)
        return results
    except (requests.Timeout, ConnectionResetError) as e:
        logging.error(f"直接API请求失败: {type(e).__name__}, 建议检查网络或重试")
    except Exception as e:
        logging.error(f"直接arXiv API请求失败: {type(e).__name__}: {str(e)}")
    return []

def get_daily_papers(topic, query="slam", max_results=10, existing_data=None):
    """获取每日论文 - 应用三重过滤机制确保无旧论文"""
    papers = {}
    web_content = {}
    
    # 获取现有数据（如果提供）
    existing_papers = existing_data.get(topic, {}) if existing_data else {}
    
    # 获取arXiv结果
    results = fetch_arxiv_results(query, max_results)
    if not results:
        logging.error(f"无法获取主题 '{topic}' 的论文")
        return {}, {}
    
    for result in results:
        try:
            # 提取基础信息
            paper_id = result.get_short_id()
            paper_key = paper_id.split('v')[0]
            title = result.title
            pdf_url = arxiv_url + 'pdf/' + paper_key
            authors = get_authors(result.authors, first_author=True)
            abstract = result.summary.replace("\n", " ")
            date = result.updated.date()
            
            # 第一重过滤：获取时直接跳过旧论文
            if date < MIN_DATE:
                continue
            
            # 使用完整标题
            short_title = title
            
            # 检查是否已有摘要
            summary = None
            if paper_key in existing_papers:
                existing_entry = existing_papers[paper_key]
                parts = existing_entry.split('|')
                if len(parts) >= 7:
                    existing_summary = parts[6].strip()
                    INVALID_SUMMARIES = ["无", "null", "", "◆ 中文摘要生成失败，请检查 API 配置后重新运行"]
                    if existing_summary and existing_summary not in INVALID_SUMMARIES and is_summary_complete(existing_summary):
                        summary = existing_summary
                        logging.info(f"使用现有摘要: {paper_key}")
                    else:
                        logging.info(f"现有摘要不完整，将重新生成: {paper_key}")
            
            # 如果没有现有摘要或无效，生成新摘要
            if not summary:
                summary = get_paper_summary(title, abstract)
                logging.info(f"生成新摘要: {paper_key}")
                # 检测生成的摘要是否完整
                if not is_summary_complete(summary):
                    logging.warning(f"生成的摘要不完整，标记为待更新: {paper_key}")
                    summary = summary + "...[摘要不完整，待更新]"
            
            # 获取官方代码链接
            code_link = get_official_code_link(paper_id)

            # 若无官方链接，尝试从摘要中提取 GitHub 链接
            if not code_link:
                github_match = re.search(
                    r'https?://(?:github\.com|[a-zA-Z0-9\-]+\.github\.io)/[^\s\)\]]*'
                    r'|(?<![.\w])(?:[a-zA-Z0-9\-]+\.github\.io/[^\s\)\],\.]+)',
                    abstract
                )
                if github_match:
                    url = github_match.group(0).rstrip('.,;')
                    if not url.startswith('http'):
                        url = 'https://' + url
                    code_link = url
                    logging.info(f"从摘要中提取 GitHub 链接: {code_link}")
                
            # 构建表格行
            code_display = "无"
            if code_link:
                code_display = f"[代码]({code_link})"
                
            papers[paper_key] = f"|{date}|{short_title}|{authors}|[{paper_key}]({pdf_url})|{code_display}|{summary}|\n"
            
            # 构建网页内容
            web_entry = f"- {date}, {title}, {authors}等, 论文: [{paper_key}]({pdf_url})"
            if code_link:
                web_entry += f", 代码: [链接]({code_link})"
            web_entry += f", 摘要: {summary}\n"
            web_content[paper_key] = web_entry
        
        except Exception as e:
            logging.error(f"处理论文出错: {str(e)}")
    
    return {topic: papers}, {topic: web_content}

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

def trim_papers(papers: dict, max_count: int = 20) -> dict:
    """保留最多max_count篇论文，按时间排序只保留最新的"""
    # 无论是否需要裁剪，都返回按日期排列的字典，保证下游消费者顺序一致。
    sorted_papers = sort_papers(papers)
    result = dict(list(sorted_papers.items())[:max_count])

    removed = len(sorted_papers) - len(result)
    if removed > 0:
        logging.info(f"裁剪 {removed} 篇论文，保留 {len(result)} 篇")
    return result

def update_json_file(filename, data_dict, active_topics=None, max_count=20):
    """更新JSON文件并应用过滤"""
    try:
        # 读取现有数据
        with open(filename, "r") as f:
            existing_data = json.load(f)

        if active_topics is not None:
            active_topics = set(active_topics)
            for topic in list(existing_data.keys()):
                if topic not in active_topics:
                    del existing_data[topic]
                    logging.info(f"清理已停用主题: {topic}")
        
        # 应用全局过滤
        for topic in list(existing_data.keys()):
            existing_data[topic] = filter_old_papers(existing_data[topic])
            # 删除空主题
            if not existing_data[topic]:
                del existing_data[topic]
                logging.info(f"清理空主题: {topic}")
                
    except (FileNotFoundError, json.JSONDecodeError):
        existing_data = {}

    # 更新数据并再次过滤
    for data in data_dict:
        for topic, papers in data.items():
            # 过滤新数据
            filtered_papers = filter_old_papers(papers)
            if not filtered_papers:
                continue
                
            if topic in existing_data:
                # 合并前过滤现有数据
                existing_data[topic] = filter_old_papers(existing_data[topic])
                existing_data[topic].update(filtered_papers)
            else:
                existing_data[topic] = filtered_papers

    # 归档完整数据到 archive.json
    archive_path = os.path.join(os.path.dirname(filename), 'archive.json')
    try:
        with open(archive_path, "r") as f:
            archive_data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        archive_data = {}

    for topic, papers in existing_data.items():
        if topic in archive_data:
            archive_data[topic].update(papers)
        else:
            archive_data[topic] = dict(papers)
    # 归档也保持日期顺序，便于非 Markdown 消费者直接使用 JSON。
    archive_data = {
        topic: sort_papers(papers)
        for topic, papers in archive_data.items()
    }
    with open(archive_path, "w") as f:
        json.dump(archive_data, f, indent=2, ensure_ascii=False)

    # 每个词条最多保留配置指定的篇数
    for topic in existing_data:
        existing_data[topic] = trim_papers(existing_data[topic], max_count=max_count)

    # 保存更新
    existing_data = {
        topic: sort_papers(papers)
        for topic, papers in existing_data.items()
    }
    with open(filename, "w") as f:
        json.dump(existing_data, f, indent=2)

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


def write_paper_table(f, papers):
    f.write('<table>\n<thead><tr><th>日期</th><th>论文</th></tr></thead>\n<tbody>\n')
    for paper in papers:
        title = html.escape(paper['title'])
        if paper['pdf']:
            title = f'<a href="{html.escape(paper["pdf"])}">{title}</a>'
        if paper['code']:
            title += f' · <a href="{html.escape(paper["code"])}">代码</a>'
        date = paper['date'].replace('-', '.')
        f.write(f'<tr><td>{date}</td><td>{title}')
        if paper['summary']:
            f.write('<details><summary>摘要</summary>')
            f.write(format_summary_html(paper['summary']))
            f.write('</details>')
        f.write('</td></tr>\n')
    f.write('</tbody>\n</table>\n\n')


def json_to_md(filename, md_filename,
               task='',
               to_web=False,
               use_title=True,
               use_tc=True,
               show_badge=True,
               use_b2t=True,
               archive=None):
    """首页展示近期论文，每个分组链接到未裁剪的完整列表。"""
    today = datetime.date.today().strftime('%Y.%m.%d')
    topics = {}
    for name, papers in read_topics(filename).items():
        recent = [p for p in papers if is_date_above_min(p['date'])]
        if recent:
            topics[name] = recent
    if archive is None:
        archive = read_topics(Path(filename).with_name('archive.json'))
    docs = '.' if to_web or Path(md_filename).parent == Path(filename).parent else './docs'
    with open(md_filename, "w", encoding="utf-8") as f:
        f.write(f'![计算机视觉论文速递 · arXiv Daily]({docs}/banner.svg)\n\n')
        f.write(f'更新于 {today} · [全部分组]({docs}/archive.md) · '
                f'[离线网页版]({docs}/index.html) · [使用说明]({docs}/README.md#浏览论文)\n\n')
        if use_tc:
            f.write('| 论文分组 | 本页速览 | 完整收录 |\n| --- | ---: | ---: |\n')
            for topic, papers in topics.items():
                slug = topic_slug(topic)
                count = len(archive.get(topic, []))
                full = f'[查看全部 {count} 篇]({docs}/topics/{slug}.md)' if count else '—'
                f.write(f'| {topic} | [{len(papers)} 篇](#{slug}) | {full} |\n')
            f.write('\n')

        for topic, papers in topics.items():
            slug = topic_slug(topic)
            f.write(f'<h2 id="{slug}">{html.escape(topic)}</h2>\n\n')
            if topic in archive:
                f.write(f'[查看全部 {len(archive[topic])} 篇 →]({docs}/topics/{slug}.md)\n\n')
            write_paper_table(f, papers)
            if use_b2t:
                f.write('[↑ 返回顶部](#top)\n\n')
        f.write(f'## 归档\n\n[浏览全部分组及历史论文]({docs}/archive.md)\n\n')
        f.write('---\n> 本列表自动生成\n')
    logging.info(f"{task} 已完成，保存到 {md_filename}")


def archive_to_md(archive_json_path, archive_md_path, active_topics=None):
    """每组一个独立文件，保留历史分组和按月导航。"""
    topics = read_topics(archive_json_path)
    if not topics:
        return {}
    folder = Path(archive_md_path).parent / 'topics'
    folder.mkdir(exist_ok=True)
    active = [name for name in active_topics or [] if name in topics]
    other = [name for name in topics if name not in active]
    with open(archive_md_path, 'w', encoding='utf-8') as f:
        f.write('# 论文归档\n\n')
        f.write(f'[← 近期论文](./index.md) · 共 {len(topics)} 个分组\n')
        for heading, names in [('当前订阅', active), ('历史分组', other)]:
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
        with (folder / f'{topic_slug(name)}.md').open('w', encoding='utf-8') as f:
            f.write(f'# {name}\n\n[← 全部分组](../archive.md) · 共 **{len(papers)}** 篇\n\n')
            if len(months) > 1:
                f.write(' · '.join(f'[{month}](#m-{month})' for month in months) + '\n')
            for month, entries in months.items():
                f.write(f'\n<h2 id="m-{month}">{month} · {len(entries)} 篇</h2>\n\n')
                write_paper_table(f, entries)
                f.write('[↑ 返回顶部](#top)\n')
    return topics


def build_library(topics, active_topics, repos_path, output):
    """将网页和数据打包为可直接离线打开的单个 HTML 文件。"""
    web = Path(__file__).parent / 'web'
    template = (web / 'index.html').read_text(encoding='utf-8')
    repos = {}
    if repos_path and Path(repos_path).exists():
        repos = json.loads(Path(repos_path).read_text(encoding='utf-8'))
    data = {
        'active': list(active_topics),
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
    data_collector = []
    data_collector_web = []
    
    # 解析配置
    keywords = config['kv']
    max_results = config['max_results']
    publish_readme = config['publish_readme']
    update_links = config['update_paper_links']
    
    # 读取现有数据（用于保留已有摘要）
    existing_data = {}
    if publish_readme and not update_links:
        try:
            with open(config['json_readme_path'], 'r') as f:
                existing_data = json.load(f)
            
            # 清理现有数据中的旧论文
            for topic in list(existing_data.keys()):
                existing_data[topic] = filter_old_papers(existing_data[topic])
                if not existing_data[topic]:
                    del existing_data[topic]
                    
        except (FileNotFoundError, json.JSONDecodeError):
            existing_data = {}
    
    logging.info(f'更新论文链接: {update_links}')
    if not update_links:
        logging.info("开始获取每日论文")
        for topic, query in keywords.items():
            logging.info(f"关键词: {topic}")
            data, data_web = get_daily_papers(topic, query=query, 
                                            max_results=max_results, 
                                            existing_data=existing_data)
            data_collector.append(data)
            data_collector_web.append(data_web)
        logging.info("获取每日论文完成")
    
    for target in ('readme', 'gitpage', 'wechat'):
        if not config[f'publish_{target}']:
            continue
        json_file = config[f'json_{target}_path']
        if update_links:
            update_paper_links(json_file)
        else:
            entries = data_collector_web if target == 'wechat' else data_collector
            update_json_file(json_file, entries, active_topics=keywords, max_count=max_results)

    if config.get('github_orgs'):
        logging.info("开始更新 GitHub 实验室仓库")
        update_github_repos(config['github_orgs'], config.get('github_repos_json_path', './docs/github-repos.json'))

    render_pages(config)


def render_pages(config):
    """从同一份本地归档生成目录、分组页面和离线论文库。"""
    active = config['keywords']
    docs = Path(config.get('md_gitpage_path', 'docs/index.md')).parent
    topics = archive_to_md(docs / 'archive.json', docs / 'archive.md', active)
    repos = config.get('github_repos_json_path', docs / 'github-repos.json') if config.get('github_orgs') else None

    for target in ('readme', 'gitpage', 'wechat'):
        if not config[f'publish_{target}']:
            continue
        md_file = config[f'md_{target}_path']
        json_to_md(config[f'json_{target}_path'], md_file, task='更新论文列表',
                   to_web=target == 'gitpage', use_b2t=target != 'gitpage', archive=topics)
        if repos and target != 'wechat':
            append_github_repos_to_md(md_file, repos)

    if config['publish_gitpage'] and topics:
        build_library(topics, active, repos, Path(config['md_gitpage_path']).with_suffix('.html'))


def is_date_above_min(date_str: str) -> bool:
    date_str = date_str.replace('**', '')
    data_part = date_str.split('-')
    # print(f"{data_part[0]}-{data_part[1]}-{data_part[2]}")
    
    if int(data_part[0]) > MIN_YEAR:
        return True
    
    if int(data_part[0]) == MIN_YEAR and int(data_part[1]) > MIN_MONTH:
        return True
    
    if int(data_part[0]) == MIN_YEAR and int(data_part[1]) == MIN_MONTH and int(data_part[2]) >= MIN_DAY:
        return True
    
    # print("False")
    return False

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
