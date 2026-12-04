# -*- coding: utf-8 -*-
"""
阶段 0 项目：豆瓣 Top250 爬取 + 数据清洗 + 保存

用途：你填完 TODO 后，这个文件能独立运行并把结果存成 movies.json
技术栈：纯 Python（requests + BeautifulSoup + json + pathlib）
课程对应：第 1~6 天全部章节都会用到，注释里标注了对应章节
"""

import json
import logging
from pathlib import Path

import requests
from bs4 import BeautifulSoup

# ---------- 第 1 天：常量与日志 ----------
BASE_URL = "https://movie.douban.com/top250"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
OUTPUT_DIR = Path("data")          # 第 6 天：pathlib 跨平台路径，别用 Windows 反斜杠
OUTPUT_FILE = OUTPUT_DIR / "movies.json"

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


# ---------- 第 4 天：函数 ----------
def fetch_page(url: str) -> str:
    """请求一个页面，返回 HTML 字符串；第 6 天异常处理用在这里"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)   # 第 6 天：超时 10 秒
        response.raise_for_status()                                 # 4xx / 5xx 直接抛异常
        return response.text
    except requests.RequestException as exc:
        # 网络错误、超时、状态码异常都会走这里。
        # 记录日志后返回空字符串，这样某一页失败不会中断整个 10 页循环。
        logger.error("请求失败：%s —— %s", url, exc)
        return ""


def parse_html(html: str) -> list[dict]:
    """解析 HTML，提取每部电影的原始数据；第 3 天列表推导式 + 字典用在这里"""
    soup = BeautifulSoup(html, "html.parser")
    items = soup.select("div.item")      # CSS 选择器，选到每部电影的容器

    movies_raw = []
    for item in items:
        raw = {}

        # 电影名：第一个 span.title 就是中文片名
        title_tag = item.select_one("span.title")
        raw["title"] = title_tag.get_text(strip=True) if title_tag else ""

        # 评分：span.rating_num，这里先取文本，转 float 交给清洗类
        rating_tag = item.select_one("span.rating_num")
        raw["rating"] = rating_tag.get_text(strip=True) if rating_tag else ""

        # 导演 + 年份：都在 div.bd 下的 <p> 里
        info_tag = item.select_one("div.bd p")
        info_text = info_tag.get_text() if info_tag else ""
        lines = [line.strip() for line in info_text.splitlines() if line.strip()]

        # 第一行形如「导演: 弗兰克·德拉邦特 主演: 蒂姆·罗宾斯」
        head = lines[0] if lines else ""
        raw["director"] = head.split("主演")[0].replace("导演:", "").strip()

        # 年份在单独一段里，形如「1994 / 美国 / 犯罪 剧情」或「1961(中国大陆) / ...」
        raw["year"] = ""
        for line in lines:
            first = line.split("/")[0].strip()
            if first[:4].isdigit():
                raw["year"] = first[:4]
                break

        movies_raw.append(raw)           # 第 3 天：列表 append
    return movies_raw


# ---------- 第 5 天：类（用类封装清洗逻辑，练面向对象） ----------
class MovieCleaner:
    """数据清洗类；第 5 天封装 + 第 3 天字符串方法用在这里"""

    @staticmethod                         # 第 5 天：静态方法，不需要 self
    def clean(raw: dict) -> dict:
        """把原始数据里的脏值清洗成标准类型"""
        cleaned = {}

        # title：strip 去前后空格，空值给「未知」
        title = str(raw.get("title", "")).strip()
        cleaned["title"] = title if title else "未知"

        # rating：转 float，转不了（空值、乱码）就给 0.0
        try:
            cleaned["rating"] = float(raw.get("rating", 0.0))
        except (TypeError, ValueError):
            cleaned["rating"] = 0.0

        # year：取前 4 位数字转 int，取不到给 0
        year_text = str(raw.get("year", "")).strip()[:4]
        cleaned["year"] = int(year_text) if year_text.isdigit() else 0

        # director：strip，空值给「未知」
        director = str(raw.get("director", "")).strip()
        cleaned["director"] = director if director else "未知"

        return cleaned


def save_json(data: list[dict], path: Path) -> None:
    """第 6 天：文件读写 + json 模块"""
    if not path.parent.exists():
        path.parent.mkdir(parents=True)

    with open(path, "w", encoding="utf-8") as f:      # 第 6 天：with 自动关闭文件
        json.dump(data, f, ensure_ascii=False, indent=2)


# ---------- 入口 ----------
def main():
    logger.info("开始爬取 %s", BASE_URL)

    all_movies = []
    for page_start in range(0, 250, 25):   # 第 2 天：for 循环，每页 25 部，共 10 页
        url = f"{BASE_URL}?start={page_start}"
        logger.info("正在请求第 %d 部起：%s", page_start + 1, url)

        html = fetch_page(url)
        raw_list = parse_html(html)
        cleaned_list = [MovieCleaner.clean(r) for r in raw_list]   # 第 3 天：列表推导式
        all_movies.extend(cleaned_list)                            # extend：逐个倒入，不是 append 整袋塞入

    logger.info("共采集 %d 部电影，写入 %s", len(all_movies), OUTPUT_FILE)
    save_json(all_movies, OUTPUT_FILE)


if __name__ == "__main__":
    main()
