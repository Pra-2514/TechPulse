
from datetime import datetime, timezone, timedelta

from database import articles_collection


def get_trending_news(
    region=None,
    category=None,
    limit=20
):

    now = datetime.now(timezone.utc)

    start_date = now - timedelta(hours=72)

    query = {
        "published_at": {
            "$gte": start_date,
            "$lte": now
        }
    }

    if region:
        query["region"] = region

    if category:
        query["category"] = category

    articles = list(
        articles_collection.find(
            query,
            {"_id": 0}
        )
    )

    category_counts = {}

    for article in articles:

        name = article.get(
            "category",
            "technology"
        )

        category_counts[name] = (
            category_counts.get(name, 0) + 1
        )

    max_count = max(
        category_counts.values(),
        default=1
    )

    for article in articles:

        published_at = article["published_at"]

        if published_at.tzinfo is None:

            published_at = published_at.replace(
                tzinfo=timezone.utc
            )

        age_hours = max(
            0,
            (
                now - published_at
            ).total_seconds() / 3600
        )

        freshness_score = max(
            0,
            100 * (1 - age_hours / 72)
        )

        category_name = article.get(
            "category",
            "technology"
        )

        popularity_score = (
            category_counts.get(category_name, 0)
            / max_count
        ) * 100

        trending_score = (
            freshness_score * 0.75
            + popularity_score * 0.25
        )

        article["trending_score"] = round(
            trending_score,
            2
        )

    articles.sort(
        key=lambda article: article["trending_score"],
        reverse=True
    )

    trending_articles = articles[:limit]

    for article in trending_articles:
        article["is_trending"] = True

    return {

        "region": region or "all",

        "category": category,

        "period_hours": 72,

        "total_candidates": len(articles),

        "total": len(trending_articles),

        "articles": trending_articles,

        "updated_at": now
    }
