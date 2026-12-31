![计算机视觉论文速递 · arXiv Daily](./banner.svg)

## 浏览论文

在首页的分组标题下点击「展开本组摘要」，可连续阅读该组的近期论文。点击「查看全部」或从 [全部分组](./archive.md) 进入分组页，可展开整组或指定月份的摘要。再次点击即可收起。点击论文标题打开 PDF，点击「摘要」可单独阅读一篇。

较大的分组会在独立页面打开当月摘要。「空间智能 · 旧检索」的整组视图展示每篇摘要的首段，点击论文编号或「展开本月摘要」可读完整摘要。

要在组内搜索，请下载 [离线网页版](./index.html) 并用浏览器打开。在 GitHub 文件页点击右上角的 **Download raw file** 即可下载单个 HTML 文件。

- 选择左侧分组，手机上点分组名左边的菜单。点击列表图标可切换为紧凑视图。
- 按 `/` 搜索当前分组的标题、作者、arXiv ID 或摘要。月份和关键词可以一起筛选。
- 点击「展开全部摘要」可连续阅读，翻页后仍保持展开。进入分组或选择月份后，按钮会变为「展开本组摘要」或「展开本月摘要」，只影响当前筛选结果。离线网页版支持一次展开「空间智能 · 旧检索」整组的完整摘要。
- 点击论文右上角的书签加入「我的收藏」。收藏保存在当前浏览器中。

## 收录范围

当前订阅从 2025 年 1 月 1 日起按 arXiv 最后更新时间（UTC）收录，包含在此期间修订的早期投稿。每日更新从各组上次收录的日期起分页获取，首页每组展示最近 15 篇。总览按 arXiv ID 去重，各分组分别计数。

「历史分组」保留停止订阅的分组。名称带「旧检索」的分组保存原来收录、但未命中当前检索式的论文。「已移出 · 与主题不符」保存核对后发现只是顺带提到主题词的论文。

每篇论文收录前会核对英文标题和摘要：主题词须出现在标题或摘要首句，或在摘要中多次出现。规则见 [config.yaml](../config.yaml) 中的 `match` 和 `require`。

## Overview

This codebase is composed of the following parts:

- `daily_arxiv.py`: main scripts to processing given configurations
- `config.yaml`: configuration file of papers' keywords etc.

## Usage

<details>
  <summary>Table of Contents</summary>

1. Fork this [repo](https://github.com/Vincentqyw/cv-arxiv-daily)
2. Edit configs:
    - Change `GITHUB_USER_NAME` and `GITHUB_USER_EMAIL` in [cv-arxiv-daily.yml](../.github/workflows/cv-arxiv-daily.yml) and [update_paper_links.yml](../.github/workflows/update_paper_links.yml)
    - Change `user_name` in [config.yaml](../config.yaml)
    - Push changes to remote repo
3. Config Github Actions
    - Enable read and write permissions: Setting -> Actions -> Workflow permissions, select `Read and write permissions` and save.
    ![](../assets/4-ga-2-1.png)
    - Enable workflows: Actions -> `I understand my workflows, go ahead and enable them` -> Select `Run Arxiv Papars Daily` in right sidebar and click `Enable workflow` -> click `Run workflow` wait about 1 min until the job update done. The same for the job `Run Update Paper Links Weekly`.
    ![](../assets/4-ga-3-1.png)
    ![](../assets/4-ga-5-1.png)
    ![](../assets/4-ga-7.png)
    ![](../assets/4-ga-8.png)
    ![](../assets/4-ga-9.png)
4. Setting Gitpages (optional)
    - Setting -> Pages -> Build an deployment. Source: `Deploy from a branch`; Branch select `main` and `/docs` folder, then save.
    ![](../assets/5-pages-1.png)
    - Now you can open gitpage: https://your_github_usrname.github.io/cv-arxiv-daily
5. Add new keywords (optional)
    - Edit `keywords` in [config.yaml](../config.yaml), you can add more filters or keywords.
    - Push changes to remote repo and re-run Github Actions Manually.

</details>

## Release plan

 We are still in the process of fully releasing. Here is the release plan:

- [x] Configuration file
- [x] Update code link
- [ ] Subscribe & Update alerting
- [ ] Support more `arxiv` filters
- [ ] Archive old papers
- [ ] Language translation ([`ChatGPT`](https://chat.openai.com/chat))
- [ ] Usefull comments
- [ ] ...
