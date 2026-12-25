
import httpx
import threading

from datetime import datetime, timezone, timedelta

from database import db

from core.status_sources import (
    STATUS_SOURCES,
    ADDITIONAL_STATUS_PAGES
)


outages_collection = db["outages"]

outage_lock = threading.Lock()


# ==========================================
# Date Conversion
# ==========================================

def parse_date(value):

    if not value:
        return None

    try:
        result = datetime.fromisoformat(
            value.replace("Z", "+00:00")
        )

        if result.tzinfo is None:
            result = result.replace(
                tzinfo=timezone.utc
            )

        return result.astimezone(timezone.utc)

    except (ValueError, TypeError, AttributeError):
        return None


# ==========================================
# Database Indexes
# ==========================================

def initialize_outage_indexes():

    outages_collection.create_index(
        [("incident_id", 1)],
        unique=True
    )

    outages_collection.create_index([
        ("company", 1),
        ("started_at", -1)
    ])

    outages_collection.create_index([
        ("status", 1),
        ("started_at", -1)
    ])

    outages_collection.create_index([
        ("started_at", -1)
    ])

    print("Outage database indexes initialized")


# ==========================================
# Statuspage Incident Parser
# ==========================================

def parse_statuspage_incidents(data, source):

    if not isinstance(data, dict):
        raise ValueError("Invalid Statuspage response")

    if not isinstance(data.get("incidents"), list):
        raise ValueError("Missing incidents list")

    incidents = []

    for item in data["incidents"]:

        if not item.get("id"):
            continue

        updates = item.get("incident_updates") or []

        updates = sorted(
            updates,
            key=lambda update:
                update.get("created_at") or "",
            reverse=True
        )

        latest_update = updates[0] if updates else {}

        incidents.append({

            "incident_id":
                f"{source['company']}:{item['id']}",

            "company": source["company"],

            "title": item.get("name"),

            "description":
                latest_update.get("body", ""),

            "status":
                item.get("status", "unknown"),

            "impact":
                item.get("impact", "unknown"),

            "affected_services": [
                component.get("name")
                for component in (
                    item.get("components") or []
                )
                if component.get("name")
            ],

            "started_at":
                parse_date(item.get("created_at")),

            "updated_at":
                parse_date(item.get("updated_at")),

            "resolved_at":
                parse_date(item.get("resolved_at")),

            "source": source["name"],

            "source_url":
                item.get("shortlink")
                or source["status_url"],

            "official_source": True,

            "fetched_at":
                datetime.now(timezone.utc)

        })

    return incidents


# ==========================================
# Google Cloud Incident Parser
# ==========================================

def parse_google_incidents(data, source):

    if not isinstance(data, list):
        raise ValueError("Invalid Google incident response")

    incidents = []

    for item in data:

        if not item.get("id"):
            continue

        latest = item.get(
            "most_recent_update"
        ) or {}

        ended_at = parse_date(
            item.get("end")
        )

        incidents.append({

            "incident_id":
                f"Google:{item['id']}",

            "company": "Google",

            "title":
                item.get("external_desc")
                or "Google Cloud incident",

            "description":
                latest.get("text", ""),

            "status":
                "resolved" if ended_at
                else "ongoing",

            "impact":
                item.get("severity", "unknown"),

            "affected_services": [
                service.get("title")
                for service in (
                    item.get("affected_products") or []
                )
                if service.get("title")
            ],

            "started_at":
                parse_date(item.get("begin")),

            "updated_at":
                parse_date(item.get("modified")),

            "resolved_at": ended_at,

            "source": source["name"],

            "source_url":
                source["status_url"],

            "official_source": True,

            "fetched_at":
                datetime.now(timezone.utc)

        })

    return incidents


# ==========================================
# Fetch Official Technical Incidents
# ==========================================

def fetch_all_outages():

    if not outage_lock.acquire(blocking=False):

        return {
            "status": "already_running"
        }

    try:

        initialize_outage_indexes()

        total_fetched = 0
        total_inserted = 0
        total_updated = 0
        successful_sources = 0

        errors = []

        for source in STATUS_SOURCES:

            try:

                response = httpx.get(

                    source["url"],

                    timeout=20,

                    follow_redirects=True,

                    headers={
                        "User-Agent": "TechPulse/1.0"
                    }

                )

                response.raise_for_status()

                data = response.json()

                if source["type"] == "google":

                    incidents = parse_google_incidents(
                        data,
                        source
                    )

                else:

                    incidents = parse_statuspage_incidents(
                        data,
                        source
                    )

                for incident in incidents:

                    result = outages_collection.update_one(

                        {
                            "incident_id":
                                incident["incident_id"]
                        },

                        {
                            "$set": incident
                        },

                        upsert=True

                    )

                    if result.upserted_id is not None:

                        total_inserted += 1

                    elif result.modified_count:

                        total_updated += 1

                total_fetched += len(incidents)

                successful_sources += 1

                print(
                    f"{source['name']}: "
                    f"{len(incidents)} incidents"
                )

            except Exception as error:

                errors.append({

                    "source": source["name"],

                    "error": str(error)

                })

                print(
                    f"{source['name']} failed: {error}"
                )

        if successful_sources == 0:

            status = "failed"

        elif errors:

            status = "partial_success"

        else:

            status = "completed"

        return {

            "status": status,

            "total_fetched": total_fetched,

            "total_inserted": total_inserted,

            "total_updated": total_updated,

            "successful_sources": successful_sources,

            "failed_sources": errors,

            "timestamp":
                datetime.now(timezone.utc)

        }

    finally:

        outage_lock.release()


# ==========================================
# Retrieve Recent Incidents
# ==========================================

def get_outages(
    company=None,
    status=None,
    days=7,
    page=1,
    limit=20
):

    now = datetime.now(timezone.utc)

    query = {

        "started_at": {

            "$gte": now - timedelta(days=days),

            "$lte": now

        }

    }

    if company:

        query["company"] = company

    if status:

        query["status"] = status

    total = outages_collection.count_documents(
        query
    )

    incidents = list(

        outages_collection.find(

            query,

            {"_id": 0}

        )

        .sort([
            ("started_at", -1),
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

        "incidents": incidents

    }


# ==========================================
# Retrieve Unresolved Incidents
# ==========================================

def get_active_outages():

    incidents = list(

        outages_collection.find(

            {

                "status": {

                    "$in": [

                        "investigating",

                        "identified",

                        "monitoring",

                        "ongoing"

                    ]

                }

            },

            {"_id": 0}

        ).sort("started_at", -1)

    )

    return {

        "total": len(incidents),

        "incidents": incidents,

        "note": (
            "Last collected provider status. "
            "Check the official source for current confirmation. "
            "An empty result does not guarantee all services "
            "are operational."
        )

    }


# ==========================================
# Official Status Sources
# ==========================================

def get_status_sources():

    return {

        "automatic_sources": STATUS_SOURCES,

        "additional_status_pages":
            ADDITIONAL_STATUS_PAGES

    }
