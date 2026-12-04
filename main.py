# -*- coding: utf-8 -*-
"""
阶段 0 项目：豆瓣 Top250 爬取 + 数据清洗 + 保存

用途：你填完 TODO 后，这个文件能独立运行并把结果存成 movies.json
技术栈：纯 Python（requests + BeautifulSoup + json + pathlib）
课程对应：Day 1-6 全部章节都会用到，注释里标注了对应章节
"""

import json
import logging
from pathlib import Path

import requests
from bs4 import BeautifulSoup

# ---------- Day 1：常量 & 日志 ----------
BASE_URL = "https://movie.douban.com/top250"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
OUTPUT_DIR = Path("data")          # Day 6：pathlib 跨平台路径，别用 Windows 反斜杠
OUTPUT_FILE = OUTPUT_DIR / "movies.json"

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


# ---------- Day 4：函数 ----------
def fetch_page(url: str) -> str:
    """请求一个页面，返回 HTML 字符串；Day 6 异常处理用在这里"""
    # TODO 1：用 requests.get 发请求，加上 HEADERS
    # TODO 2：用 Day 6 学的 try/except 包裹网络请求，超时设 10 秒
    # TODO 3：raise_for_status() 检查 4xx/5xx 错误
    pass


def parse_html(html: str) -> list[dict]:
    """解析 HTML，提取每部电影的原始数据；Day 3 列表推导式 + 字典用在这里"""
    soup = BeautifulSoup(html, "html.parser")
    items = soup.select("div.item")      # CSS 选择器，选到每部电影的容器

    movies_raw = []
    for item in items:
        raw = {}
        # TODO 4：从 item 里提取这几个字段（用 .select_one() + .get_text(strip=True)）
        #   raw["title"]       —— 电影名
        #   raw["rating"]      —— 评分（转成 float）
        #   raw["year"]        —— 年份（从 span 里切出来，转成 int）
        #   raw["director"]    —— 导演
        movies_raw.append(raw)           # Day 3：列表 append
    return movies_raw


# ---------- Day 5：类（用类封装清洗逻辑，练 OOP） ----------
class MovieCleaner:
    """数据清洗类；Day 5 封装 + Day 3 字符串方法用在这里"""

    @staticmethod                         # Day 5：静态方法，不需要 self
    def clean(raw: dict) -> dict:
        """把原始数据里的脏值清洗成标准类型"""
        cleaned = {}
        # TODO 5：逐个字段做清洗
        #   title：strip 去前后空格
        #   rating：try/except 转 float，转不了给默认值 0.0
        #   year：用字符串切片或 split 拿到年份数字，转 int
        #   director：strip
        #   如果某字段为空，设为 "未知"
        return cleaned


def save_json(data: list[dict], path: Path) -> None:
    """Day 6：文件读写 + json 模块"""
    # TODO 6：
    #   if not path.parent.exists(): path.parent.mkdir(parents=True)
    #   with open(path, "w", encoding="utf-8") as f: json.dump(data, f, ensure_ascii=False, indent=2)
    #   用 Day 6 的 with 语句，别忘了 encoding="utf-8"


# ---------- 入口 ----------
def main():
    logger.info("开始爬取 %s", BASE_URL)

    all_movies = []
    for page_start in range(0, 250, 25):   # Day 2：for 循环，每页 25 部，共 10 页
        url = f"{BASE_URL}?start={page_start}"
        logger.info("正在请求第 %d 部起：%s", page_start + 1, url)

        # TODO 7：补全下面三行
        #   html = fetch_page(url)
        #   raw_list = parse_html(html)
        #   cleaned_list = [MovieCleaner.clean(r) for r in raw_list]   # Day 3：列表推导式
        #   all_movies.extend(cleaned_list)

    logger.info("共采集 %d 部电影，写入 %s", len(all_movies), OUTPUT_FILE)
    # TODO 8：补 save_json(all_movies, OUTPUT_FILE)


if __name__ == "__main__":
    main()
