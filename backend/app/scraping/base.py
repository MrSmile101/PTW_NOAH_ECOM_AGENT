"""Khung spider chung cho các trang công thức nấu ăn Việt.

Mỗi spider kế thừa `RecipeSpider`, khai báo:
  - SITE: tên trang (lưu vào recipes.source_site)
  - BASE_URL, SELECTORS: CSS selector cho từng trường
  - list_recipe_urls(): sinh danh sách URL công thức cần cào
Rồi `parse(html, url)` trả về `RawRecipe` chuẩn hoá.

Nguyên tắc (claude.md §5.3):
  - Idempotent theo source_url.
  - Tôn trọng robots.txt + rate limit (REQUEST_DELAY_SECONDS).
  - Chỉ cào trang có trong SOURCES.md.
"""

from __future__ import annotations

import time
from collections.abc import Iterator
from dataclasses import dataclass, field

import httpx
from selectolax.parser import HTMLParser

DEFAULT_HEADERS = {
    "User-Agent": "NutriMatchBot/0.1 (+https://example.com/bot; contact: dev@example.com)",
    "Accept-Language": "vi-VN,vi;q=0.9",
}
REQUEST_DELAY_SECONDS = 1.5
REQUEST_TIMEOUT_SECONDS = 20.0


@dataclass
class RawIngredientLine:
    raw_text: str
    quantity: float | None = None
    unit: str | None = None
    name_guess: str | None = None


@dataclass
class RawRecipe:
    source_url: str
    source_site: str
    title: str
    description: str | None = None
    instructions: str | None = None
    image_url: str | None = None
    servings: int | None = None
    prep_minutes: int | None = None
    ingredient_lines: list[RawIngredientLine] = field(default_factory=list)


class RecipeSpider:
    SITE: str = ""
    BASE_URL: str = ""
    # CSS selector giả định — chỉnh theo HTML thật khi triển khai từng trang.
    SELECTORS: dict[str, str] = {
        "title": "h1",
        "description": "meta[name=description]",
        "image": "meta[property='og:image']",
        "ingredient_item": "ul.ingredients li, .recipe-ingredients li",
        "instruction_step": "ol.instructions li, .recipe-directions li",
        "servings": ".recipe-yield, .servings",
        "time": ".recipe-time, .cook-time",
    }

    def __init__(self, client: httpx.Client | None = None) -> None:
        self._client = client or httpx.Client(
            headers=DEFAULT_HEADERS, timeout=REQUEST_TIMEOUT_SECONDS, follow_redirects=True
        )

    # --- Ghi đè ở spider con ---
    def list_recipe_urls(self) -> Iterator[str]:
        raise NotImplementedError

    def parse(self, html: str, url: str) -> RawRecipe:
        raise NotImplementedError

    # --- Dùng chung ---
    def fetch(self, url: str) -> str:
        resp = self._client.get(url)
        resp.raise_for_status()
        time.sleep(REQUEST_DELAY_SECONDS)
        return resp.text

    def crawl(self, limit: int | None = None) -> Iterator[RawRecipe]:
        for i, url in enumerate(self.list_recipe_urls()):
            if limit is not None and i >= limit:
                break
            html = self.fetch(url)
            yield self.parse(html, url)

    @staticmethod
    def dom(html: str) -> HTMLParser:
        return HTMLParser(html)

    def close(self) -> None:
        self._client.close()
