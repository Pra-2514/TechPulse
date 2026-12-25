
import re
import calendar
import threading

from datetime import datetime, timezone

import feedparser
import httpx

from bs4 import BeautifulSoup

from database import videos_collection


# ==========================================
# Technology Video Sources
# ==========================================

VIDEO_SOURCES = [

    {
        "name": "Marques Brownlee",
        "channel_id": "UCBJycsmduvYEL83R_U4JriQ",
        "region": "global",
        "category": "gadgets"
    },

    {
        "name": "NASA",
        "channel_id": "UCLA_DiR1FfKNvjuUpBHmylQ",
        "region": "global",
        "category": "space-technology"
    },

    {
        "name": "Google",
        "channel_id": "UCK8sQmJBp8GCxrOtXWBpyEA",
        "region": "global",
        "category": "technology"
    },

    {
        "name": "Technical Guruji",
        "channel_id": "UCOhHO2ICt0ti9KAh-QHvttQ",
        "region": "india",
        "category": "gadgets"
    },

    {
        "name": "ISRO",
        "channel_id": "UCw5hEVOTfz_AfzsNFWyNlNg",
        "region": "india",
        "category": "space-technology"
    }

]


# ==========================================
# Video Fetch Lock
# ==========================================

video_fetch_lock = threading.Lock()


# ==========================================
# Generate YouTube RSS Feed URL
# ==========================================

def get_video_feed_url(channel_id):

    return (
        "https://www.youtube.com/feeds/videos.xml"
        f"?channel_id={channel_id}"
    )


# ==========================================
# Clean HTML Description
# ==========================================

def clean_description(description):

    if not description:

        return ""

    return BeautifulSoup(
        description,
        "html.parser"
    ).get_text(" ", strip=True)


# ==========================================
# Fetch Videos From YouTube Channel
# ==========================================

def fetch_channel_videos(source):

    feed_url = get_video_feed_url(
        source["channel_id"]
    )

    response = httpx.get(

        feed_url,

        timeout=20,

        follow_redirects=True,

        headers={
            "User-Agent": "TechPulse/1.0"
        }

    )

    response.raise_for_status()

    feed = feedparser.parse(response.content)

    if feed.bozo and not feed.entries:

        raise ValueError("Unable to parse video feed")

    videos = []

    for entry in feed.entries:

        video_id = entry.get("yt_videoid")

        if not video_id:

            continue

        if not re.fullmatch(
            r"[A-Za-z0-9_-]{11}",
            video_id
        ):

            continue


        # Publication Date

        published_at = None

        published_parsed = entry.get(
            "published_parsed"
        )

        if published_parsed:

            published_at = datetime.fromtimestamp(

                calendar.timegm(published_parsed),

                tz=timezone.utc

            )


        # Video Description

        description = clean_description(

            entry.get("media_description")

            or entry.get("summary")

            or ""

        )


        # Video Document

        video = {

            "video_id": video_id,

            "title":
                entry.get("title", "Untitled Video"),

            "description": description,

            "source": source["name"],

            "region": source["region"],

            "category": source["category"],

            "thumbnail_url":
                f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg",

            "video_url":
                f"https://www.youtube.com/watch?v={video_id}",

            "published_at": published_at,

            "fetched_at":
                datetime.now(timezone.utc)

        }

        videos.append(video)

    return videos


# ==========================================
# Fetch All Technology Videos
# ==========================================

def fetch_all_videos():

    if not video_fetch_lock.acquire(
        blocking=False
    ):

        return {

            "status": "already_running",

            "message":
                "Video collection is already running"

        }

    total_fetched = 0

    total_inserted = 0

    failed_sources = []

    successful_sources = 0

    try:

        print("Starting technology video collection...")


        for source in VIDEO_SOURCES:

            try:

                videos = fetch_channel_videos(
                    source
                )

                total_fetched += len(videos)

                inserted = 0

                for video in videos:

                    result = videos_collection.update_one(

                        {
                            "video_id": video["video_id"]
                        },

                        {
                            "$setOnInsert": video
                        },

                        upsert=True

                    )

                    if result.upserted_id is not None:

                        inserted += 1

                        total_inserted += 1

                successful_sources += 1

                print(
                    f"{source['name']}: "
                    f"{len(videos)} fetched, "
                    f"{inserted} inserted"
                )

            except Exception as error:

                failed_sources.append({

                    "source": source["name"],

                    "error": str(error)

                })

                print(
                    f"Video fetch failed for "
                    f"{source['name']}: {error}"
                )


        # Determine Collection Status

        if successful_sources == 0:

            status = "failed"

        elif failed_sources:

            status = "partial_success"

        else:

            status = "completed"


        return {

            "status": status,

            "total_fetched": total_fetched,

            "total_inserted": total_inserted,

            "successful_sources": successful_sources,

            "failed_sources": failed_sources,

            "timestamp":
                datetime.now(timezone.utc).isoformat()

        }

    finally:

        video_fetch_lock.release()


# ==========================================
# Retrieve Videos From MongoDB
# ==========================================

def get_videos(

    region=None,

    category=None,

    page=1,

    limit=20

):

    query = {}


    # Region Filter

    if region:

        query["region"] = region


    # Category Filter

    if category:

        query["category"] = category


    # Count Videos

    total = videos_collection.count_documents(
        query
    )


    # Retrieve Videos

    videos = list(

        videos_collection.find(

            query,

            {"_id": 0}

        )

        .sort([

            ("published_at", -1),

            ("_id", -1)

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

        "videos": videos

    }
