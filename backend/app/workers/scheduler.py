"""Job cào công thức định kỳ (claude.md §2 - workers).

MVP dùng APScheduler in-process. Khi tải lớn -> chuyển sang Celery + Redis
(đã chừa cấu hình trong docker-compose.yml).

Bật bằng biến môi trường ENABLE_SCRAPING_SCHEDULER=true.
"""

from __future__ import annotations

import logging

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

logger = logging.getLogger("nutrimatch.workers")


def run_scrape_job() -> None:
    """Điểm vào cho job cào. Triển khai import ở PR sau.

    Dự kiến:
      for site, spider_cls in SPIDERS.items():
          if not is_source_approved(site): continue
          spider = spider_cls()
          for raw in spider.crawl(limit=...):
              upsert_recipe(db, raw)   # idempotent theo source_url
    """
    logger.info("run_scrape_job: chưa triển khai — bỏ qua")


def start_scheduler() -> BackgroundScheduler:
    scheduler = BackgroundScheduler(timezone="Asia/Ho_Chi_Minh")
    # Mỗi ngày 03:00 giờ VN
    scheduler.add_job(
        run_scrape_job,
        CronTrigger(hour=3, minute=0),
        id="scrape_recipes",
        replace_existing=True,
    )
    scheduler.start()
    logger.info("Scheduler cào công thức đã khởi động")
    return scheduler
