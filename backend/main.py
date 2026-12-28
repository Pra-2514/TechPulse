
from contextlib import asynccontextmanager
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

from pymongo.errors import PyMongoError
from starlette.concurrency import run_in_threadpool

from config import settings

from database import (
    client,
    initialize_database,
    check_database_connection,
    get_database_stats
)


# ==========================================
# Production Configuration
# ==========================================

IS_PRODUCTION = (
    settings.APP_ENV.strip().lower() == "production"
)


# ==========================================
# Import All API Routers
# ==========================================

from routes.news import router as news_router
from routes.scheduler import router as scheduler_router
from routes.search import router as search_router
from routes.trending import router as trending_router
from routes.analytics import router as analytics_router
from routes.videos import router as videos_router
from routes.history import router as history_router
from routes.archive import router as archive_router
from routes.outages import router as outages_router

from services.scheduler_service import (
    start_scheduler,
    stop_scheduler,
    get_scheduler_status
)

from services.outage_service import (
    initialize_outage_indexes
)


# ==========================================
# Application Lifespan
# ==========================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    print("=" * 60)
    print("Starting TechPulse Backend")
    print(f"Environment: {settings.APP_ENV}")
    print("=" * 60)

    try:

        await run_in_threadpool(
            initialize_database
        )

        await run_in_threadpool(
            initialize_outage_indexes
        )

        print("Database initialization completed")

        await run_in_threadpool(
            start_scheduler
        )

        print("Automatic news collection enabled")
        print("Automatic video collection enabled")
        print("Official outage monitoring enabled")
        print("TechPulse backend ready")

        print("=" * 60)

        yield

    finally:

        print("Stopping TechPulse backend...")

        try:

            await run_in_threadpool(
                stop_scheduler
            )

        finally:

            client.close()

        print("MongoDB connection closed")
        print("TechPulse backend stopped")


# ==========================================
# FastAPI Application
# ==========================================

app = FastAPI(

    title="TechPulse API",

    description=(
        "Global and Indian technology news platform "
        "with software engineering news, company updates, "
        "official technical outage monitoring, "
        "technology videos, history and news archives."
    ),

    version=settings.APP_VERSION,

    lifespan=lifespan,

    docs_url=None if IS_PRODUCTION else "/docs",

    redoc_url=None if IS_PRODUCTION else "/redoc",

    openapi_url=None if IS_PRODUCTION else "/openapi.json"

)


# ==========================================
# Production Security Middleware
# ==========================================

@app.middleware("http")
async def production_security(
    request: Request,
    call_next
):

    if IS_PRODUCTION and request.method not in {
        "GET",
        "HEAD",
        "OPTIONS"
    }:

        response = JSONResponse(

            status_code=403,

            content={
                "detail": (
                    "Manual write operations are "
                    "disabled in production."
                )
            }

        )

    else:

        response = await call_next(request)

    response.headers["X-Content-Type-Options"] = (
        "nosniff"
    )

    response.headers["X-Frame-Options"] = (
        "DENY"
    )

    response.headers["Referrer-Policy"] = (
        "strict-origin-when-cross-origin"
    )

    return response


# ==========================================
# CORS Configuration
# ==========================================

allowed_origins = [
    settings.FRONTEND_URL.rstrip("/")
]

if not IS_PRODUCTION:

    allowed_origins.extend([

        "http://localhost:5173",

        "http://127.0.0.1:5173"

    ])


app.add_middleware(

    CORSMiddleware,

    allow_origins=list(set(allowed_origins)),

    allow_credentials=False,

    allow_methods=(
        ["GET", "HEAD", "OPTIONS"]
        if IS_PRODUCTION
        else ["*"]
    ),

    allow_headers=["*"]

)


# ==========================================
# Register All Routers
# ==========================================

app.include_router(news_router)

app.include_router(scheduler_router)

app.include_router(search_router)

app.include_router(trending_router)

app.include_router(analytics_router)

app.include_router(videos_router)

app.include_router(history_router)

app.include_router(archive_router)

app.include_router(outages_router)


# ==========================================
# Root API
# ==========================================

@app.get("/", tags=["Platform"])
def root():

    return {

        "project": "TechPulse",

        "status": "Backend Running",

        "version": settings.APP_VERSION,

        "description":
            "Global and Indian Technology News Platform",

        "access": "Public",

        "authentication_required": False

    }


# ==========================================
# Health Check - Corrected
# ==========================================

@app.get("/api/health", tags=["Platform"])
def health_check():

    database_connected = check_database_connection()

    scheduler_status = get_scheduler_status()

    data = {

        "status": (
            "healthy"
            if database_connected
            else "degraded"
        ),

        "database": (
            "connected"
            if database_connected
            else "disconnected"
        ),

        "scheduler": scheduler_status,

        "timestamp": datetime.now(timezone.utc)

    }

    return JSONResponse(

        status_code=(
            200 if database_connected else 503
        ),

        content=jsonable_encoder(data)

    )


# ==========================================
# Platform Information
# ==========================================

@app.get("/api/info", tags=["Platform"])
def platform_info():

    return {

        "platform": "TechPulse",

        "version": settings.APP_VERSION,

        "coverage": [

            "Global",

            "India"

        ],

        "backend": "FastAPI",

        "frontend": "React",

        "database": "MongoDB",

        "access": "Public",

        "authentication_required": False,

        "news_refresh_minutes":
            settings.NEWS_REFRESH_MINUTES,

        "video_refresh_minutes": 30,

        "outage_refresh_minutes": 5,

        "features": [

            "Latest Technology News",

            "Global Technology News",

            "Indian Technology News",

            "Software Engineering News",

            "Software Updates",

            "Developer Tools",

            "Programming News",

            "Company Wise News",

            "Official Company Announcements",

            "Technical Outage Monitoring",

            "Artificial Intelligence News",

            "Cloud Computing",

            "Cybersecurity News",

            "Trending News",

            "News Search",

            "Technology Videos",

            "Technology History",

            "Historical News Archive",

            "News Analytics",

            "Automatic News Collection"

        ]

    }


# ==========================================
# Database Connection Status
# ==========================================

@app.get(
    "/api/database/status",
    tags=["Database"]
)
def database_status():

    connected = check_database_connection()

    return {

        "database": settings.DATABASE_NAME,

        "status": (
            "connected"
            if connected
            else "disconnected"
        )

    }


# ==========================================
# Database Statistics
# ==========================================

@app.get(
    "/api/database/stats",
    tags=["Database"]
)
def database_statistics():

    try:

        return get_database_stats()

    except PyMongoError:

        raise HTTPException(

            status_code=503,

            detail="Database unavailable"

        )
