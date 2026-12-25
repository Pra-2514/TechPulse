
import re

from datetime import datetime, timezone

from database import history_collection

from core.history_data import HISTORY_DATA


# ==========================================
# Seed Technology History
# ==========================================

def seed_history():

    inserted = 0

    for event in HISTORY_DATA:

        document = {

            **event,

            "created_at":
                datetime.now(timezone.utc)

        }

        result = history_collection.update_one(

            {
                "year": event["year"],
                "title": event["title"]
            },

            {
                "$setOnInsert": document
            },

            upsert=True

        )

        if result.upserted_id is not None:

            inserted += 1

    return {

        "status": "completed",

        "inserted": inserted,

        "total_events":
            history_collection.count_documents({})

    }


# ==========================================
# Retrieve Technology History
# ==========================================

def get_history(

    region=None,

    category=None,

    year=None,

    decade=None,

    keyword=None,

    sort="asc",

    page=1,

    limit=50

):

    query = {}


    # Region Filter

    if region:

        query["region"] = region


    # Category Filter

    if category:

        query["category"] = category


    # Year and Decade Filters

    if year is not None:

        query["year"] = year

    elif decade is not None:

        query["year"] = {

            "$gte": decade,

            "$lt": decade + 10

        }


    # Keyword Search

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
            }

        ]


    # Sorting

    direction = 1 if sort == "asc" else -1


    # Count Events

    total = history_collection.count_documents(
        query
    )


    # Retrieve Events

    events = list(

        history_collection.find(

            query,

            {"_id": 0}

        )

        .sort([

            ("year", direction),

            ("title", 1),

            ("_id", 1)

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

        "events": events

    }


# ==========================================
# Retrieve History Categories
# ==========================================

def get_history_categories():

    categories = sorted(

        history_collection.distinct(
            "category"
        )

    )

    return {

        "categories": categories

    }


# ==========================================
# Retrieve Available Years and Decades
# ==========================================

def get_history_years():

    years = sorted(

        history_collection.distinct(
            "year"
        )

    )

    decades = sorted({

        (year // 10) * 10

        for year in years

    })

    return {

        "years": years,

        "decades": decades

    }

