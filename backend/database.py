
from pymongo import (
    MongoClient,
    ASCENDING,
    DESCENDING,
    TEXT
)

from pymongo.errors import PyMongoError

from config import settings


# ==========================================
# MongoDB Connection
# ==========================================

client = MongoClient(

    settings.MONGODB_URL,

    serverSelectionTimeoutMS=5000,

    tz_aware=True

)

db = client[settings.DATABASE_NAME]


# ==========================================
# Database Collections
# ==========================================

articles_collection = db["articles"]

sources_collection = db["sources"]

categories_collection = db["categories"]

fetch_logs_collection = db["fetch_logs"]

videos_collection = db["videos"]

history_collection = db["history"]


# ==========================================
# Database Connection Check
# ==========================================

def check_database_connection():

    try:

        client.admin.command("ping")

        return True

    except PyMongoError:

        return False


# ==========================================
# Initialize Database
# ==========================================

def initialize_database():

    client.admin.command("ping")

    print("=" * 60)

    print("MongoDB connected successfully")

    print(f"Database: {settings.DATABASE_NAME}")


    # Required Collections

    required_collections = [

        "articles",

        "sources",

        "categories",

        "fetch_logs",

        "videos",

        "history"

    ]

    existing_collections = db.list_collection_names()

    for collection_name in required_collections:

        if collection_name not in existing_collections:

            db.create_collection(collection_name)

            print(
                f"Collection created: {collection_name}"
            )


    # ======================================
    # NEWS ARTICLE INDEXES
    # ======================================

    articles_collection.create_index(

        [("url", ASCENDING)],

        unique=True

    )

    articles_collection.create_index([

        ("published_at", DESCENDING)

    ])

    articles_collection.create_index([

        ("region", ASCENDING),

        ("published_at", DESCENDING)

    ])

    articles_collection.create_index([

        ("category", ASCENDING),

        ("published_at", DESCENDING)

    ])

    articles_collection.create_index([

        ("region", ASCENDING),

        ("category", ASCENDING),

        ("published_at", DESCENDING)

    ])

    articles_collection.create_index([

        ("title", TEXT),

        ("description", TEXT)

    ])

    print("News article indexes initialized")


    # ======================================
    # COMPANY NEWS INDEXES
    # ======================================

    articles_collection.create_index([

        ("company", ASCENDING),

        ("published_at", DESCENDING)

    ])

    articles_collection.create_index([

        ("companies", ASCENDING),

        ("published_at", DESCENDING)

    ])

    print("Company news indexes initialized")


    # ======================================
    # SOFTWARE NEWS PRIORITY INDEXES
    # ======================================

    articles_collection.create_index([

        ("priority_score", DESCENDING),

        ("published_at", DESCENDING)

    ])

    articles_collection.create_index([

        ("category", ASCENDING),

        ("priority_score", DESCENDING),

        ("published_at", DESCENDING)

    ])

    print("Software news indexes initialized")


    # ======================================
    # OFFICIAL NEWS INDEXES
    # ======================================

    articles_collection.create_index([

        ("official_source", ASCENDING),

        ("published_at", DESCENDING)

    ])

    print("Official news indexes initialized")


    # ======================================
    # VIDEO RELATED NEWS INDEXES
    # ======================================

    articles_collection.create_index([

        ("has_video", ASCENDING),

        ("published_at", DESCENDING)

    ])

    print("Article video indexes initialized")


    # ======================================
    # NEWS UPDATE INDEXES
    # ======================================

    articles_collection.create_index([

        ("updated_at", DESCENDING)

    ])

    articles_collection.create_index([

        ("last_seen_at", DESCENDING)

    ])

    print("News update indexes initialized")


    # ======================================
    # PUBLISHER INDEXES
    # ======================================

    articles_collection.create_index([

        ("source", ASCENDING),

        ("published_at", DESCENDING)

    ])

    sources_collection.create_index(

        [("name", ASCENDING)],

        unique=True

    )

    sources_collection.create_index([

        ("status", ASCENDING)

    ])

    print("Publisher indexes initialized")


    # ======================================
    # CATEGORY INDEXES
    # ======================================

    categories_collection.create_index(

        [("name", ASCENDING)],

        unique=True

    )


    # ======================================
    # FETCH LOG INDEXES
    # ======================================

    fetch_logs_collection.create_index([

        ("timestamp", DESCENDING)

    ])


    # ======================================
    # TECHNOLOGY VIDEO INDEXES
    # ======================================

    videos_collection.create_index(

        [("video_id", ASCENDING)],

        unique=True

    )

    videos_collection.create_index([

        ("published_at", DESCENDING)

    ])

    videos_collection.create_index([

        ("region", ASCENDING),

        ("published_at", DESCENDING)

    ])

    videos_collection.create_index([

        ("category", ASCENDING),

        ("published_at", DESCENDING)

    ])

    videos_collection.create_index([

        ("region", ASCENDING),

        ("category", ASCENDING),

        ("published_at", DESCENDING)

    ])

    print("Technology video indexes initialized")


    # ======================================
    # TECHNOLOGY HISTORY INDEXES
    # ======================================

    history_collection.create_index(

        [

            ("year", ASCENDING),

            ("title", ASCENDING)

        ],

        unique=True

    )

    history_collection.create_index([

        ("year", ASCENDING)

    ])

    history_collection.create_index([

        ("region", ASCENDING),

        ("year", ASCENDING)

    ])

    history_collection.create_index([

        ("category", ASCENDING),

        ("year", ASCENDING)

    ])

    history_collection.create_index([

        ("region", ASCENDING),

        ("category", ASCENDING),

        ("year", ASCENDING)

    ])

    history_collection.create_index([

        ("title", TEXT),

        ("description", TEXT)

    ])

    print("Technology history indexes initialized")

    print("News archive indexes initialized")

    print("Database initialization completed")

    print("=" * 60)

    return True


# ==========================================
# Database Statistics
# ==========================================

def get_database_stats():

    from datetime import (
        datetime,
        timezone,
        timedelta
    )

    now = datetime.now(timezone.utc)

    last_24_hours = now - timedelta(hours=24)

    last_7_days = now - timedelta(days=7)

    dated_articles = {

        "published_at": {
            "$type": "date"
        }

    }

    software_categories = [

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

    stats = {

        "database": settings.DATABASE_NAME,

        "status": "connected",


        # ==================================
        # General News Statistics
        # ==================================

        "total_articles":
            articles_collection.count_documents({}),

        "global_articles":
            articles_collection.count_documents({
                "region": "global"
            }),

        "india_articles":
            articles_collection.count_documents({
                "region": "india"
            }),


        # ==================================
        # Latest News Statistics
        # ==================================

        "latest_24h_articles":
            articles_collection.count_documents({

                "published_at": {

                    "$gte": last_24_hours,

                    "$lte": now

                }

            }),

        "recent_7day_articles":
            articles_collection.count_documents({

                "published_at": {

                    "$gte": last_7_days,

                    "$lte": now

                }

            }),


        # ==================================
        # Software News Statistics
        # ==================================

        "software_articles":
            articles_collection.count_documents({

                "category": {
                    "$in": software_categories
                }

            }),

        "software_engineering_articles":
            articles_collection.count_documents({
                "category": "software-engineering"
            }),

        "software_update_articles":
            articles_collection.count_documents({
                "category": "software-updates"
            }),

        "developer_tool_articles":
            articles_collection.count_documents({
                "category": "developer-tools"
            }),

        "programming_articles":
            articles_collection.count_documents({
                "category": "programming"
            }),

        "company_news_articles":
            articles_collection.count_documents({
                "category": "company-news"
            }),

        "technical_outage_articles":
            articles_collection.count_documents({
                "category": "technical-outages"
            }),

        "cybersecurity_articles":
            articles_collection.count_documents({
                "category": "cybersecurity"
            }),

        "cloud_computing_articles":
            articles_collection.count_documents({
                "category": "cloud-computing"
            }),

        "ai_articles":
            articles_collection.count_documents({
                "category": "artificial-intelligence"
            }),

        "it_industry_articles":
            articles_collection.count_documents({
                "category": "it-industry"
            }),

        "gadget_articles":
            articles_collection.count_documents({
                "category": "gadgets"
            }),


        # ==================================
        # Company Statistics
        # ==================================

        "total_companies":
            len(articles_collection.distinct(
                "companies"
            )),

        "microsoft_articles":
            articles_collection.count_documents({
                "companies": "Microsoft"
            }),

        "google_articles":
            articles_collection.count_documents({
                "companies": "Google"
            }),

        "amazon_articles":
            articles_collection.count_documents({
                "companies": "Amazon"
            }),

        "github_articles":
            articles_collection.count_documents({
                "companies": "GitHub"
            }),

        "openai_articles":
            articles_collection.count_documents({
                "companies": "OpenAI"
            }),

        "tcs_articles":
            articles_collection.count_documents({
                "companies": "TCS"
            }),

        "infosys_articles":
            articles_collection.count_documents({
                "companies": "Infosys"
            }),


        # ==================================
        # Official Publisher Statistics
        # ==================================

        "official_articles":
            articles_collection.count_documents({
                "official_source": True
            }),

        "articles_with_video":
            articles_collection.count_documents({
                "has_video": True
            }),


        # ==================================
        # Source Statistics
        # ==================================

        "total_sources":
            sources_collection.count_documents({}),

        "active_sources":
            sources_collection.count_documents({
                "status": "active"
            }),

        "failed_sources":
            sources_collection.count_documents({
                "status": "failed"
            }),

        "total_categories":
            categories_collection.count_documents({}),

        "total_fetch_logs":
            fetch_logs_collection.count_documents({}),


        # ==================================
        # Technology Video Statistics
        # ==================================

        "total_videos":
            videos_collection.count_documents({}),

        "global_videos":
            videos_collection.count_documents({
                "region": "global"
            }),

        "india_videos":
            videos_collection.count_documents({
                "region": "india"
            }),

        "ai_videos":
            videos_collection.count_documents({
                "category": "artificial-intelligence"
            }),

        "space_videos":
            videos_collection.count_documents({
                "category": "space-technology"
            }),

        "gadget_videos":
            videos_collection.count_documents({
                "category": "gadgets"
            }),


        # ==================================
        # Technology History Statistics
        # ==================================

        "total_history_events":
            history_collection.count_documents({}),

        "global_history_events":
            history_collection.count_documents({
                "region": "global"
            }),

        "india_history_events":
            history_collection.count_documents({
                "region": "india"
            }),

        "computer_history_events":
            history_collection.count_documents({
                "category": "computers"
            }),

        "internet_history_events":
            history_collection.count_documents({
                "category": "internet"
            }),

        "ai_history_events":
            history_collection.count_documents({
                "category": "artificial-intelligence"
            }),

        "space_history_events":
            history_collection.count_documents({
                "category": "space-technology"
            }),

        "electronics_history_events":
            history_collection.count_documents({
                "category": "electronics"
            }),

        "digital_history_events":
            history_collection.count_documents({
                "category": "digital-technology"
            }),


        # ==================================
        # Archive Statistics
        # ==================================

        "total_archived_articles":
            articles_collection.count_documents(
                dated_articles
            ),

        "global_archived_articles":
            articles_collection.count_documents({

                **dated_articles,

                "region": "global"

            }),

        "india_archived_articles":
            articles_collection.count_documents({

                **dated_articles,

                "region": "india"

            }),

        "undated_articles":
            articles_collection.count_documents({

                "published_at": {

                    "$not": {
                        "$type": "date"
                    }

                }

            }),

        "statistics_generated_at": now

    }

    return stats
