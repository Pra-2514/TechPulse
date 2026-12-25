
import re

from datetime import datetime, timedelta, timezone

from database import articles_collection


# ==========================================
# Retrieve Archived News
# ==========================================

def get_archived_news(
    region=None,
    category=None,
    year=None,
    month=None,
    start_date=None,
    end_date=None,
    keyword=None,
    sort="latest",
    page=1,
    limit=20
):

    query = {}

    # Region filter

    if region:
        query["region"] = region

    # Category filter

    if category:
        query["category"] = category

    # Publication date filter

    date_filter = {
        "$type": "date"
    }

    if year is not None:

        selected_month = month or 1

        start = datetime(
            year,
            selected_month,
            1,
            tzinfo=timezone.utc
        )

        if month is None:

            end = datetime(
                year + 1,
                1,
                1,
                tzinfo=timezone.utc
            )

        elif month == 12:

            end = datetime(
                year + 1,
                1,
                1,
                tzinfo=timezone.utc
            )

        else:

            end = datetime(
                year,
                month + 1,
                1,
                tzinfo=timezone.utc
            )

        date_filter["$gte"] = start
        date_filter["$lt"] = end

    # Custom starting date

    if start_date:

        custom_start = datetime.combine(
            start_date,
            datetime.min.time(),
            tzinfo=timezone.utc
        )

        if "$gte" in date_filter:

            date_filter["$gte"] = max(
                date_filter["$gte"],
                custom_start
            )

        else:

            date_filter["$gte"] = custom_start

    # Custom ending date

    if end_date:

        custom_end = datetime.combine(
            end_date + timedelta(days=1),
            datetime.min.time(),
            tzinfo=timezone.utc
        )

        if "$lt" in date_filter:

            date_filter["$lt"] = min(
                date_filter["$lt"],
                custom_end
            )

        else:

            date_filter["$lt"] = custom_end

    query["published_at"] = date_filter

    # Keyword search

    if keyword:

        safe_keyword = re.escape(keyword)

        query["$or"] = [

            {
                "title": {
                    "$regex": safe_keyword,
                    "$options": "i"
                }
            },

            {
                "description": {
                    "$regex": safe_keyword,
                    "$options": "i"
                }
            },

            {
                "source": {
                    "$regex": safe_keyword,
                    "$options": "i"
                }
            }
        ]

    # Sorting

    direction = -1 if sort == "latest" else 1

    # Total matching articles

    total = articles_collection.count_documents(
        query
    )

    # Retrieve articles

    articles = list(

        articles_collection.find(
            query,
            {"_id": 0}
        )

        .sort([
            ("published_at", direction),
            ("_id", direction)
        ])

        .skip((page - 1) * limit)

        .limit(limit)
    )

    return {

        "total": total,

        "page": page,

        "limit": limit,

        "total_pages":
            (total + limit - 1) // limit,

        "articles": articles
    }


# ==========================================
# Available Archive Years
# ==========================================

def get_archive_years():

    pipeline = [

        {
            "$match": {
                "published_at": {
                    "$type": "date"
                }
            }
        },

        {
            "$group": {

                "_id": {
                    "$year": "$published_at"
                },

                "total": {
                    "$sum": 1
                }
            }
        },

        {
            "$sort": {
                "_id": -1
            }
        }
    ]

    results = list(
        articles_collection.aggregate(pipeline)
    )

    return {

        "years": [

            {
                "year": item["_id"],
                "total": item["total"]
            }

            for item in results
        ]
    }


# ==========================================
# Archive Statistics
# ==========================================

def get_archive_stats():

    dated_articles = {
        "published_at": {
            "$type": "date"
        }
    }

    oldest = articles_collection.find_one(

        dated_articles,

        {
            "_id": 0,
            "published_at": 1
        },

        sort=[
            ("published_at", 1)
        ]
    )

    newest = articles_collection.find_one(

        dated_articles,

        {
            "_id": 0,
            "published_at": 1
        },

        sort=[
            ("published_at", -1)
        ]
    )

    return {

        "total_archived_articles":
            articles_collection.count_documents(
                dated_articles
            ),

        "global_articles":
            articles_collection.count_documents({
                **dated_articles,
                "region": "global"
            }),

        "india_articles":
            articles_collection.count_documents({
                **dated_articles,
                "region": "india"
            }),

        "oldest_article_date":
            oldest["published_at"]
            if oldest else None,

        "newest_article_date":
            newest["published_at"]
            if newest else None
    }
