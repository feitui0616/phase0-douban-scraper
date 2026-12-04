# 阶段 0 项目：豆瓣 Top250 爬取

## 这是什么

你自己写的第一个 Python 项目。填完 `main.py` 里的 8 个 TODO 后，运行就能得到
`data/movies.json`——里面有豆瓣 Top250 每部电影的名字、评分、年份、导演。

**学习目标（按 Day 6 收尾验收）**
- ✅ GitHub 上有这个项目的仓库
- ✅ 至少 1 个完整 commit 历史（不是一坨未提交的文件）
- ✅ 跑通能出 json 文件
- ✅ 能独立讲清每个函数在干嘛

## 先装依赖（命令行里执行）

```bash
pip install requests beautifulsoup4
```

## 运行

```bash
python main.py
```

## Git 完整操作（照着敲一遍，就是你的第一个 commit）

```bash
# 1. 让这个文件夹被 Git 管理
git init

# 2. 把所有文件放进暂存区
git add .

# 3. 打第一个存档点
git commit -m "Phase0: init douban scraper skeleton"

# 4. 去 GitHub 网页版 "New repository"，名字叫 phase0-douban-scraper，
#    创建后会给你一个地址，类似 https://github.com/feitui/phase0-douban-scraper.git
#    把下面这行里的地址换成你的
git remote add origin https://github.com/feitui/phase0-douban-scraper.git

# 5. 推上去
git push -u origin main
```

每完成一个 TODO（比如 TODO 1 和 TODO 2 写完），就 `git add . && git commit -m "完成 TODO 1+2"`，
养成小步提交的习惯——面试官看 GitHub 历史时，**commit 粒度**比项目大小更能体现规范。
