
from datetime import datetime, timezone

from apscheduler.schedulers.background import (
    BackgroundScheduler
)

from config import settings
from database import check_database_connection
from services.news_service import fetch_all_news


scheduler = BackgroundScheduler(
    timezone="UTC"
)

JOB_ID = "automatic_news_refresh"

last_run = None
last_result = None


def scheduled_news_fetch():

    global last_run, last_result

    last_run = datetime.now(timezone.utc)

    print("Automatic news collection started")

    try:

        if not check_database_connection():

            last_result = {
                "status": "failed",
                "message": "MongoDB unavailable"
            }

            print("MongoDB unavailable")
            return

        last_result = fetch_all_news()

        print("Automatic news collection finished")

        print(last_result)

    except Exception as error:

        last_result = {
            "status": "failed",
            "error": str(error)
        }

        print(f"Scheduler error: {error}")


def start_scheduler():

    if scheduler.running:
        return

    scheduler.add_job(

        scheduled_news_fetch,

        trigger="interval",

        minutes=settings.NEWS_REFRESH_MINUTES,

        id=JOB_ID,

        name="Automatic Technology News Refresh",

        replace_existing=True,

        max_instances=1,

        coalesce=True,

        misfire_grace_time=300,

        next_run_time=datetime.now(timezone.utc)
    )

    scheduler.start()

    print("TechPulse scheduler started")

    print(
        "News refresh interval: "
        f"{settings.NEWS_REFRESH_MINUTES} minutes"
    )


def stop_scheduler():

    if scheduler.running:

        scheduler.shutdown(wait=True)

        print("TechPulse scheduler stopped")


def get_scheduler_status():

    job = scheduler.get_job(JOB_ID)

    next_run = None

    if job:

        next_run = getattr(
            job,
            "next_run_time",
            None
        )

    return {

        "scheduler_status": (
            "running"
            if scheduler.running
            else "stopped"
        ),

        "automatic_refresh": scheduler.running,

        "refresh_interval_minutes":
            settings.NEWS_REFRESH_MINUTES,

        "last_run": last_run,

        "next_run": next_run,

        "last_result": last_result
    }
