
from datetime import datetime, timezone, timedelta

from database import (
    articles_collection,
    sources_collection,
    fetch_logs_collection
)


def get_dashboard_analytics():

    now = datetime.now(timezone.utc)

    last_24_hours = now - timedelta(hours=24)

    total_articles = (
        articles_collection.count_documents({})
    )

    global_articles = (
        articles_collection.count_documents({
            "region": "global"
        })
    )

    india_articles = (
        articles_collection.count_documents({
            "region": "india"
        })
    )

    recent_articles = (
        articles_collection.count_documents({
            "published_at": {
                "$gte": last_24_hours,
                "$lte": now
            }
        })
    )

    total_publishers = len(
        articles_collection.distinct("source")
    )

    total_categories = len(
        articles_collection.distinct("category")
    )

    latest_fetch = fetch_logs_collection.find_one(
        {},
        {"_id": 0},
        sort=[("timestamp", -1)]
    )

    return {

        "total_articles": total_articles,

        "global_articles": global_articles,

        "india_articles": india_articles,

        "articles_last_24_hours": recent_articles,

        "total_publishers": total_publishers,

        "total_categories": total_categories,

        "global_percentage": round(
            global_articles / total_articles * 100,
            2
        ) if total_articles else 0,

        "india_percentage": round(
            india_articles / total_articles * 100,
            2
        ) if total_articles else 0,

        "last_fetch": latest_fetch,

        "updated_at": now
    }


def get_category_analytics():

    pipeline = [

        {
            "$group": {
                "_id": "$category",
                "total_articles": {"$sum": 1}
            }
        },

        {"$sort": {"total_articles": -1}},

        {
            "$project": {
                "_id": 0,
                "category": "$_id",
                "total_articles": 1
            }
        }
    ]

    return list(
        articles_collection.aggregate(pipeline)
    )


def get_source_analytics():

    pipeline = [

        {
            "$group": {
                "_id": "$source",
                "total_articles": {"$sum": 1}
            }
        },

        {"$sort": {"total_articles": -1}},

        {
            "$project": {
                "_id": 0,
                "source": "$_id",
                "total_articles": 1
            }
        }
    ]

    return list(
        articles_collection.aggregate(pipeline)
    )


def get_daily_analytics(days=7):

    now = datetime.now(timezone.utc)

    today = now.replace(
        hour=0,
        minute=0,
        second=0,
        microsecond=0
    )

    start_date = today - timedelta(days=days - 1)

    pipeline = [

        {
            "$match": {
                "published_at": {
                    "$gte": start_date,
                    "$lte": now
                }
            }
        },

        {
            "$group": {
                "_id": {
                    "$dateToString": {
                        "format": "%Y-%m-%d",
                        "date": "$published_at",
                        "timezone": "UTC"
                    }
                },
                "total_articles": {"$sum": 1}
            }
        },

        {"$sort": {"_id": 1}}
    ]

    results = list(
        articles_collection.aggregate(pipeline)
    )

    counts = {
        item["_id"]: item["total_articles"]
        for item in results
    }

    daily_data = []

    for index in range(days):

        date = (
            start_date + timedelta(days=index)
        ).strftime("%Y-%m-%d")

        daily_data.append({
            "date": date,
            "total_articles": counts.get(date, 0)
        })

    return daily_data
