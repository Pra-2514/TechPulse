
import re
import calendar

from datetime import datetime, timezone, timedelta
from urllib.parse import urlparse, urljoin

import httpx
import feedparser

from bs4 import BeautifulSoup

from utils.categorizer import categorize_news


# ==========================================
# News Collection Configuration
# ==========================================

MAX_ARTICLES_PER_SOURCE = 30

RECENT_NEWS_DAYS = 7

BREAKING_NEWS_HOURS = 24


# ==========================================
# Official Publisher Domains
# ==========================================

OFFICIAL_DOMAINS = {

    "Microsoft": [
        "microsoft.com"
    ],

    "Google": [
        "google.com",
        "googleblog.com"
    ],

    "Amazon": [
        "aws.amazon.com",
        "amazon.com"
    ],

    "GitHub": [
        "github.blog",
        "github.com"
    ],

    "OpenAI": [
        "openai.com"
    ],

    "Docker": [
        "docker.com"
    ],

    "JetBrains": [
        "jetbrains.com"
    ],

    "Hugging Face": [
        "huggingface.co"
    ],

    "TCS": [
        "tcs.com"
    ],

    "Infosys": [
        "infosys.com"
    ],

    "Wipro": [
        "wipro.com"
    ],

    "HCLTech": [
        "hcltech.com"
    ]

}


# ==========================================
# Company Identification
# ==========================================

COMPANY_KEYWORDS = {

    "Microsoft": [
        "Microsoft",
        "Microsoft 365",
        "Microsoft Word",
        "Azure",
        "Visual Studio",
        "Windows 11"
    ],

    "Google": [
        "Google",
        "Google Cloud",
        "Gemini",
        "Android"
    ],

    "Amazon": [
        "Amazon",
        "AWS",
        "Amazon Web Services"
    ],

    "GitHub": [
        "GitHub",
        "GitHub Copilot"
    ],

    "OpenAI": [
        "OpenAI",
        "ChatGPT"
    ],

    "Apple": [
        "Apple",
        "macOS",
        "iPhone"
    ],

    "Meta": [
        "Meta",
        "Facebook",
        "WhatsApp",
        "Instagram"
    ],

    "IBM": [
        "IBM"
    ],

    "Oracle": [
        "Oracle"
    ],

    "NVIDIA": [
        "NVIDIA"
    ],

    "Docker": [
        "Docker"
    ],

    "JetBrains": [
        "JetBrains",
        "IntelliJ",
        "PyCharm"
    ],

    "TCS": [
        "TCS",
        "Tata Consultancy Services"
    ],

    "Infosys": [
        "Infosys"
    ],

    "Wipro": [
        "Wipro"
    ],

    "HCLTech": [
        "HCLTech",
        "HCL Technologies"
    ],

    "Tech Mahindra": [
        "Tech Mahindra"
    ]

}


# ==========================================
# Software News Priority
# ==========================================

CATEGORY_PRIORITY = {

    "technical-outages": 100,

    "cybersecurity": 95,

    "software-updates": 90,

    "software-engineering": 90,

    "developer-tools": 90,

    "company-news": 85,

    "programming": 85,

    "artificial-intelligence": 85,

    "cloud-computing": 85,

    "devops": 85,

    "it-industry": 80,

    "software": 80,

    "startups": 65,

    "semiconductors": 60,

    "space-technology": 55,

    "robotics": 55,

    "technology": 50,

    "gadgets": 40

}


# ==========================================
# Clean HTML Content
# ==========================================

def clean_html(content):

    if not content:

        return ""

    soup = BeautifulSoup(
        str(content),
        "html.parser"
    )

    for tag in soup([
        "script",
        "style",
        "iframe"
    ]):

        tag.decompose()

    return soup.get_text(
        " ",
        strip=True
    )


# ==========================================
# Validate Article URL
# ==========================================

def valid_url(url):

    if not url:

        return False

    try:

        parsed = urlparse(url)

        return (
            parsed.scheme in ["http", "https"]
            and bool(parsed.netloc)
        )

    except ValueError:

        return False


# ==========================================
# Check Official Publisher Domain
# ==========================================

def is_official_source(url, company):

    if not company or not valid_url(url):

        return False

    domain = urlparse(url).hostname or ""

    domain = domain.lower()

    allowed_domains = OFFICIAL_DOMAINS.get(
        company,
        []
    )

    return any(

        domain == allowed

        or domain.endswith("." + allowed)

        for allowed in allowed_domains

    )


# ==========================================
# Identify Companies Mentioned in News
# ==========================================

def identify_companies(
    title,
    description,
    source
):

    text = f"{title} {description}"

    companies = []

    configured_company = source.get("company")

    if configured_company:

        companies.append(configured_company)

    for company, keywords in COMPANY_KEYWORDS.items():

        for keyword in keywords:

            pattern = (
                r"(?<!\w)"
                + re.escape(keyword)
                + r"(?!\w)"
            )

            if re.search(
                pattern,
                text,
                re.IGNORECASE
            ):

                if company not in companies:

                    companies.append(company)

                break

    return companies


# ==========================================
# Parse Original Publication Date
# ==========================================

def extract_published_date(entry):

    published = entry.get(
        "published_parsed"
    )

    if not published:

        return None

    try:

        return datetime.fromtimestamp(

            calendar.timegm(published),

            tz=timezone.utc

        )

    except (
        ValueError,
        TypeError,
        OverflowError,
        OSError
    ):

        return None


# ==========================================
# Parse Article Update Date
# ==========================================

def extract_updated_date(entry):

    updated = entry.get(
        "updated_parsed"
    )

    if not updated:

        return None

    try:

        return datetime.fromtimestamp(

            calendar.timegm(updated),

            tz=timezone.utc

        )

    except (
        ValueError,
        TypeError,
        OverflowError,
        OSError
    ):

        return None


# ==========================================
# Extract Publisher Information
# ==========================================

def extract_publisher(entry, source):

    publisher = entry.get("source")

    if publisher:

        publisher_name = publisher.get("title")

        if publisher_name:

            return publisher_name

    return source["name"]


# ==========================================
# Extract Article Image
# ==========================================

def extract_image(entry, article_url=""):

    for media in entry.get(
        "media_thumbnail",
        []
    ):

        url = media.get("url")

        if valid_url(url):

            return url

    for media in entry.get(
        "media_content",
        []
    ):

        url = media.get("url")

        media_type = media.get("type", "")

        medium = media.get("medium", "")

        if (

            medium == "image"

            or media_type.startswith("image/")

        ) and valid_url(url):

            return url

    for enclosure in entry.get(
        "enclosures",
        []
    ):

        media_type = enclosure.get("type", "")

        url = enclosure.get("href")

        if (

            media_type.startswith("image/")

            and valid_url(url)

        ):

            return url

    html = entry.get("summary", "")

    for content in entry.get("content", []):

        html += content.get("value", "")

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    image = soup.find("img")

    if image:

        image_url = image.get("src")

        if image_url:

            image_url = urljoin(
                article_url,
                image_url
            )

            if valid_url(image_url):

                return image_url

    return None


# ==========================================
# Validate YouTube Video URL
# ==========================================

def extract_youtube_id(url):

    if not valid_url(url):

        return None

    parsed = urlparse(url)

    domain = (parsed.hostname or "").lower()

    video_id = None

    if domain == "youtu.be":

        video_id = parsed.path.strip("/")

    elif domain in [

        "youtube.com",

        "www.youtube.com",

        "m.youtube.com",

        "youtube-nocookie.com",

        "www.youtube-nocookie.com"

    ]:

        if parsed.path == "/watch":

            from urllib.parse import parse_qs

            video_id = parse_qs(
                parsed.query
            ).get("v", [None])[0]

        elif parsed.path.startswith(
            ("/embed/", "/shorts/")
        ):

            video_id = parsed.path.split("/")[2]

    if video_id and re.fullmatch(

        r"[A-Za-z0-9_-]{11}",

        video_id

    ):

        return video_id

    return None


# ==========================================
# Extract Related Article Video
# ==========================================

def extract_video(entry):

    html = entry.get("summary", "")

    for content in entry.get("content", []):

        html += content.get("value", "")

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    for iframe in soup.find_all("iframe"):

        url = iframe.get("src")

        if url and url.startswith("//"):

            url = "https:" + url

        video_id = extract_youtube_id(url)

        if video_id:

            return {

                "video_id": video_id,

                "video_url":
                    f"https://www.youtube.com/watch?v={video_id}",

                "embed_url":
                    f"https://www.youtube-nocookie.com/embed/{video_id}",

                "video_source": "YouTube",

                "video_origin": "publisher-feed"

            }

    return None


# ==========================================
# Calculate News Freshness
# ==========================================

def calculate_freshness(published_at):

    if published_at is None:

        return {

            "is_recent": False,

            "is_latest_24h": False,

            "publication_date_available": False

        }

    now = datetime.now(timezone.utc)

    age = now - published_at

    valid_age = age >= timedelta(0)

    return {

        "is_recent":

            valid_age

            and age <= timedelta(
                days=RECENT_NEWS_DAYS
            ),

        "is_latest_24h":

            valid_age

            and age <= timedelta(
                hours=BREAKING_NEWS_HOURS
            ),

        "publication_date_available": True

    }


# ==========================================
# Calculate Software News Priority
# ==========================================

def calculate_priority(
    category,
    source,
    official
):

    score = CATEGORY_PRIORITY.get(
        category,
        50
    )

    score += source.get(
        "priority",
        5
    )

    if official:

        score += 10

    return score


# ==========================================
# Fetch and Process RSS News
# ==========================================

def fetch_rss_feed(source):

    response = httpx.get(

        source["url"],

        timeout=20,

        follow_redirects=True,

        headers={

            "User-Agent": "TechPulse/1.0",

            "Accept":
                "application/rss+xml, application/atom+xml, application/xml, text/xml"

        }

    )

    response.raise_for_status()

    feed = feedparser.parse(
        response.content
    )

    if feed.bozo and not feed.entries:

        raise ValueError(
            f"Invalid RSS feed: {source['name']}"
        )

    articles = []

    seen_urls = set()

    for entry in feed.entries[
        :MAX_ARTICLES_PER_SOURCE
    ]:

        title = clean_html(
            entry.get("title", "")
        )

        url = entry.get("link")

        if not title or not valid_url(url):

            continue

        if url in seen_urls:

            continue

        seen_urls.add(url)

        description = clean_html(

            entry.get("summary")

            or entry.get("description")

            or ""

        )

        published_at = extract_published_date(
            entry
        )

        updated_at = extract_updated_date(
            entry
        )

        # Ignore invalid future publication dates

        if (

            published_at

            and published_at >
                datetime.now(timezone.utc)
                + timedelta(minutes=10)

        ):

            published_at = None

        category = categorize_news(

            title,

            description,

            source.get(
                "category",
                "technology"
            )

        )

        companies = identify_companies(

            title,

            description,

            source

        )

        company = (

            companies[0]

            if companies

            else None

        )

        official = is_official_source(
            url,
            company
        )

        freshness = calculate_freshness(
            published_at
        )

        priority = calculate_priority(

            category,

            source,

            official

        )

        video = extract_video(entry)

        article = {

            "title": title,

            "description": description,

            "url": url,

            "image_url": extract_image(
                entry,
                url
            ),

            "source": extract_publisher(
                entry,
                source
            ),

            "feed_source": source["name"],

            "source_url": source["url"],

            "author": entry.get(
                "author",
                ""
            ),

            "company": company,

            "companies": companies,

            "category": category,

            "region": source.get(
                "region",
                "global"
            ),

            "country":

                "India"

                if source.get("region") == "india"

                else None,

            "language": "en",

            "published_at": published_at,

            "updated_at": updated_at,

            "fetched_at":
                datetime.now(timezone.utc),

            "official_source": official,

            "source_type":

                "official-company"

                if official

                else "news-publisher",

            "priority_score": priority,

            "is_recent":
                freshness["is_recent"],

            "is_latest_24h":
                freshness["is_latest_24h"],

            "publication_date_available":
                freshness["publication_date_available"],

            "is_trending": False,

            "keywords": companies,

            "has_video": video is not None,

            "video": video

        }

        articles.append(article)

    return articles


# ==========================================
# Compatibility With Existing News Service
# ==========================================

def fetch_news_from_source(source):

    return fetch_rss_feed(source)


def fetch_source_news(source):

    return fetch_rss_feed(source)
