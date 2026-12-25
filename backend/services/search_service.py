
from datetime import datetime, timezone, timedelta
from pymongo import ASCENDING, DESCENDING

from database import articles_collection


def search_news(
    keyword=None,
    region=None,
    category=None,
    source=None,
    days=None,
    sort_by="latest",
    page=1,
    limit=20
):

    query = {}

    keyword = keyword.strip() if keyword else None

    # Keyword search
    if keyword:
        query["$text"] = {
            "$search": keyword
        }

    # Region filter
    if region:
        query["region"] = region

    # Category filter
    if category:
        query["category"] = category

    # Publisher filter
    if source:
        query["source"] = source

    # Publication date filter
    if days:

        start_date = (
            datetime.now(timezone.utc)
            - timedelta(days=days)
        )

        query["published_at"] = {
            "$gte": start_date
        }

    # Count matching articles
    total = articles_collection.count_documents(
        query
    )

    projection = {"_id": 0}

    # Sorting
    if sort_by == "oldest":

        sort_order = [
            ("published_at", ASCENDING),
            ("_id", ASCENDING)
        ]

    elif sort_by == "relevance" and keyword:

        projection["score"] = {
            "$meta": "textScore"
        }

        sort_order = [
            ("score", {"$meta": "textScore"}),
            ("published_at", DESCENDING),
            ("_id", DESCENDING)
        ]

    else:

        sort_order = [
            ("published_at", DESCENDING),
            ("fetched_at", DESCENDING),
            ("_id", DESCENDING)
        ]

    articles = list(

        articles_collection.find(
            query,
            projection
        )

        .sort(sort_order)

        .skip((page - 1) * limit)

        .limit(limit)
    )

    return {

        "keyword": keyword,

        "filters": {
            "region": region,
            "category": category,
            "source": source,
            "days": days,
            "sort_by": sort_by
        },

        "total": total,

        "page": page,

        "limit": limit,

        "total_pages": (
            total + limit - 1
        ) // limit,

        "articles": articles
    }


def get_available_categories(region=None):

    query = {}

    if region:
        query["region"] = region

    pipeline = [

        {"$match": query},

        {
            "$group": {
                "_id": "$category",
                "article_count": {"$sum": 1}
            }
        },

        {"$sort": {"article_count": -1}},

        {
            "$project": {
                "_id": 0,
                "category": "$_id",
                "article_count": 1
            }
        }
    ]

    return list(
        articles_collection.aggregate(pipeline)
    )


def get_available_sources(region=None):

    query = {}

    if region:
        query["region"] = region

    pipeline = [

        {"$match": query},

        {
            "$group": {
                "_id": "$source",
                "article_count": {"$sum": 1}
            }
        },

        {"$sort": {"article_count": -1}},

        {
            "$project": {
                "_id": 0,
                "source": "$_id",
                "article_count": 1
            }
        }
    ]

    return list(
        articles_collection.aggregate(pipeline)
    )
