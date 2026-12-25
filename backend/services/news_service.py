
import re
import threading

from datetime import datetime, timezone, timedelta
from concurrent.futures import ThreadPoolExecutor

from database import (
    articles_collection,
    sources_collection,
    categories_collection,
    fetch_logs_collection
)

from core.news_sources import NEWS_SOURCES

from services.rss_service import fetch_rss_feed

from utils.categorizer import categorize_news


# ==========================================
# News Collection Configuration
# ==========================================

fetch_lock = threading.Lock()

MAX_WORKERS = 5

RECENT_NEWS_DAYS = 7


# ==========================================
# Software News Categories
# ==========================================

SOFTWARE_CATEGORIES = [

    "software",
    "software-updates",
    "software-engineering",
    "developer-tools",
    "programming",
    "company-news",
    "technical-outages",
    "artificial-intelligence",
    "cloud-computing",
    "cybersecurity",
    "devops",
    "it-industry"

]


# ==========================================
# Collect News From Individual Source
# ==========================================

def collect_source(source):

    try:

        articles = fetch_rss_feed(source)

        inserted = 0
        updated = 0

        for article in articles:

            document = article.copy()

            document["last_seen_at"] = datetime.now(
                timezone.utc
            )

            # Preserve previously known publication
            # dates when a feed temporarily omits them.

            if document.get("published_at") is None:

                document.pop("published_at", None)

            if document.get("updated_at") is None:

                document.pop("updated_at", None)

            first_fetched_at = document.pop(
                "fetched_at",
                datetime.now(timezone.utc)
            )

            # Update existing records and insert new ones.

            result = articles_collection.update_one(

                {
                    "url": article["url"]
                },

                {
                    "$set": document,

                    "$setOnInsert": {
                        "fetched_at": first_fetched_at
                    }
                },

                upsert=True

            )

            if result.upserted_id is not None:

                inserted += 1

            elif result.modified_count:

                updated += 1


            # Register news category

            categories_collection.update_one(

                {
                    "name": article["category"]
                },

                {
                    "$setOnInsert": {

                        "name": article["category"],

                        "created_at":
                            datetime.now(timezone.utc)

                    }
                },

                upsert=True

            )


        # Update source status

        sources_collection.update_one(

            {
                "name": source["name"]
            },

            {
                "$set": {

                    "name": source["name"],

                    "url": source["url"],

                    "region": source.get(
                        "region",
                        "global"
                    ),

                    "company": source.get("company"),

                    "category": source.get(
                        "category",
                        "technology"
                    ),

                    "status": "active",

                    "last_fetch":
                        datetime.now(timezone.utc),

                    "last_error": None

                }
            },

            upsert=True

        )

        print(
            f"{source['name']}: "
            f"{len(articles)} fetched, "
            f"{inserted} inserted, "
            f"{updated} updated"
        )

        return {

            "source": source["name"],

            "status": "completed",

            "fetched": len(articles),

            "inserted": inserted,

            "updated": updated

        }

    except Exception as error:

        print(
            f"News source failed: "
            f"{source['name']} | {error}"
        )

        try:

            sources_collection.update_one(

                {
                    "name": source["name"]
                },

                {
                    "$set": {

                        "url": source["url"],

                        "region": source.get(
                            "region",
                            "global"
                        ),

                        "status": "failed",

                        "last_error": str(error),

                        "last_attempt":
                            datetime.now(timezone.utc)

                    }
                },

                upsert=True

            )

        except Exception:

            pass

        return {

            "source": source["name"],

            "status": "failed",

            "fetched": 0,

            "inserted": 0,

            "updated": 0,

            "error": str(error)

        }


# ==========================================
# Collect All Technology News
# ==========================================

def fetch_all_news():

    if not fetch_lock.acquire(blocking=False):

        return {

            "status": "already_running",

            "message":
                "News collection is already running"

        }

    started_at = datetime.now(timezone.utc)

    try:

        print("=" * 60)

        print("Starting TechPulse news collection...")

        print("=" * 60)

        with ThreadPoolExecutor(
            max_workers=MAX_WORKERS
        ) as executor:

            results = list(

                executor.map(
                    collect_source,
                    NEWS_SOURCES
                )

            )

        successful_sources = sum(

            1 for result in results

            if result["status"] == "completed"

        )

        failed_sources = [

            result for result in results

            if result["status"] == "failed"

        ]

        total_fetched = sum(

            result["fetched"]

            for result in results

        )

        total_inserted = sum(

            result["inserted"]

            for result in results

        )

        total_updated = sum(

            result["updated"]

            for result in results

        )

        if successful_sources == 0:

            status = "failed"

        elif failed_sources:

            status = "partial_success"

        else:

            status = "completed"

        completed_at = datetime.now(timezone.utc)

        summary = {

            "status": status,

            "total_sources": len(NEWS_SOURCES),

            "successful_sources": successful_sources,

            "failed_sources": failed_sources,

            "total_fetched": total_fetched,

            "total_inserted": total_inserted,

            "total_updated": total_updated,

            "source_results": results,

            "started_at": started_at,

            "timestamp": completed_at,

            "duration_seconds": round(

                (completed_at - started_at)
                .total_seconds(),

                2

            )

        }

        fetch_logs_collection.insert_one(
            summary.copy()
        )

        print("=" * 60)

        print("News collection finished")

        print(f"Fetched: {total_fetched}")

        print(f"Inserted: {total_inserted}")

        print(f"Updated: {total_updated}")

        print("=" * 60)

        return summary

    finally:

        fetch_lock.release()


# ==========================================
# Calculate Current Article Freshness
# ==========================================

def enrich_article(article):

    now = datetime.now(timezone.utc)

    published_at = article.get("published_at")

    article["is_recent"] = False

    article["is_latest_24h"] = False

    article["publication_date_available"] = False

    article["age_hours"] = None

    if isinstance(published_at, datetime):

        if published_at.tzinfo is None:

            published_at = published_at.replace(
                tzinfo=timezone.utc
            )

        age = now - published_at

        article["publication_date_available"] = True

        if age >= timedelta(0):

            article["age_hours"] = round(

                age.total_seconds() / 3600,

                2

            )

            article["is_recent"] = (

                age <= timedelta(days=7)

            )

            article["is_latest_24h"] = (

                age <= timedelta(hours=24)

            )

    article["has_video"] = bool(
        article.get("video")
    )

    return article


# ==========================================
# Retrieve Technology News
# ==========================================

def get_news(

    region=None,

    category=None,

    page=1,

    limit=20,

    company=None,

    software_only=False,

    days=None,

    sort_by="latest",

    official_only=False

):

    page = max(1, int(page))

    limit = min(100, max(1, int(limit)))

    query = {}

    if region:

        query["region"] = region

    if category:

        query["category"] = category

    elif software_only:

        query["category"] = {

            "$in": SOFTWARE_CATEGORIES

        }

    if company:

        company_pattern = {

            "$regex": "^" + re.escape(company) + "$",

            "$options": "i"

        }

        query["$or"] = [

            {"company": company_pattern},

            {"companies": company_pattern}

        ]

    if official_only:

        query["official_source"] = True

    if days is not None:

        now = datetime.now(timezone.utc)

        query["published_at"] = {

            "$gte":
                now - timedelta(days=days),

            "$lte": now

        }

    total = articles_collection.count_documents(
        query
    )

    if sort_by == "priority":

        now = datetime.now(timezone.utc)

        pipeline = [

            {
                "$match": query
            },

            {
                "$addFields": {

                    "_ranking_score": {

                        "$add": [

                            {
                                "$ifNull": [
                                    "$priority_score",
                                    50
                                ]
                            },

                            {
                                "$switch": {

                                    "branches": [

                                        {
                                            "case": {

                                                "$and": [

                                                    {
                                                        "$gte": [

                                                            "$published_at",

                                                            now - timedelta(
                                                                hours=24
                                                            )

                                                        ]
                                                    },

                                                    {
                                                        "$lte": [
                                                            "$published_at",
                                                            now
                                                        ]
                                                    }

                                                ]
                                            },

                                            "then": 60

                                        },

                                        {
                                            "case": {

                                                "$and": [

                                                    {
                                                        "$gte": [

                                                            "$published_at",

                                                            now - timedelta(
                                                                days=7
                                                            )

                                                        ]
                                                    },

                                                    {
                                                        "$lte": [
                                                            "$published_at",
                                                            now
                                                        ]
                                                    }

                                                ]
                                            },

                                            "then": 25

                                        }

                                    ],

                                    "default": 0

                                }
                            }

                        ]

                    }

                }

            },

            {
                "$sort": {

                    "_ranking_score": -1,

                    "published_at": -1,

                    "_id": -1

                }
            },

            {
                "$skip": (page - 1) * limit
            },

            {
                "$limit": limit
            },

            {
                "$project": {

                    "_id": 0,

                    "_ranking_score": 0

                }
            }

        ]

        articles = list(

            articles_collection.aggregate(
                pipeline
            )

        )

    else:

        direction = 1 if sort_by == "oldest" else -1

        articles = list(

            articles_collection.find(

                query,

                {"_id": 0}

            )

            .sort([

                ("published_at", direction),

                ("fetched_at", direction),

                ("_id", direction)

            ])

            .skip((page - 1) * limit)

            .limit(limit)

        )

    articles = [

        enrich_article(article)

        for article in articles

    ]

    return {

        "total": total,

        "page": page,

        "limit": limit,

        "total_pages":
            (total + limit - 1) // limit,

        "articles": articles

    }


# ==========================================
# Latest Software Engineering News
# ==========================================

def get_software_news(

    region=None,

    page=1,

    limit=20,

    days=7

):

    return get_news(

        region=region,

        software_only=True,

        days=days,

        sort_by="priority",

        page=page,

        limit=limit

    )


# ==========================================
# Company Wise Technology News
# ==========================================

def get_company_news(

    company,

    page=1,

    limit=20,

    days=7

):

    return get_news(

        company=company,

        days=days,

        sort_by="latest",

        page=page,

        limit=limit

    )


# ==========================================
# Latest Technical Incident Reports
# ==========================================

def get_outage_news(

    page=1,

    limit=20,

    days=7

):

    return get_news(

        category="technical-outages",

        days=days,

        sort_by="latest",

        page=page,

        limit=limit

    )


# ==========================================
# Official Company Announcements
# ==========================================

def get_official_news(

    page=1,

    limit=20,

    days=7

):

    return get_news(

        official_only=True,

        days=days,

        sort_by="latest",

        page=page,

        limit=limit

    )


# ==========================================
# Available Technology Companies
# ==========================================

def get_companies():

    pipeline = [

        {
            "$match": {

                "companies": {

                    "$type": "array"

                }

            }
        },

        {
            "$unwind": "$companies"
        },

        {
            "$group": {

                "_id": "$companies",

                "total_articles": {

                    "$sum": 1

                }

            }
        },

        {
            "$sort": {

                "total_articles": -1,

                "_id": 1

            }
        },

        {
            "$project": {

                "_id": 0,

                "company": "$_id",

                "total_articles": 1

            }
        }

    ]

    return {

        "companies": list(

            articles_collection.aggregate(
                pipeline
            )

        )

    }
