
import httpx
import feedparser

from concurrent.futures import ThreadPoolExecutor
from core.news_sources import NEWS_SOURCES


def check_source(source):

    try:

        response = httpx.get(
            source["url"],
            timeout=15,
            follow_redirects=True,
            headers={
                "User-Agent": "TechPulse/1.0"
            }
        )

        response.raise_for_status()

        feed = feedparser.parse(response.content)

        if feed.entries:

            return (
                True,
                f"WORKING | {source['name']} | "
                f"{len(feed.entries)} articles"
            )

        return (
            False,
            f"EMPTY OR INVALID | {source['name']}"
        )

    except Exception as error:

        return (
            False,
            f"FAILED | {source['name']} | {error}"
        )


if __name__ == "__main__":

    print("=" * 60)
    print("TechPulse News Sources Testing")
    print("=" * 60)

    with ThreadPoolExecutor(max_workers=5) as executor:

        results = list(
            executor.map(
                check_source,
                NEWS_SOURCES
            )
        )

    for success, message in results:

        print(message)

    working = sum(
        1 for success, _ in results
        if success
    )

    print("=" * 60)

    print("Total sources:", len(NEWS_SOURCES))
    print("Working sources:", working)
    print("Failed sources:", len(NEWS_SOURCES) - working)

    print("=" * 60)
