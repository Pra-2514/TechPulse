
import re


# ==========================================
# TechPulse News Categories
# ==========================================

CATEGORY_KEYWORDS = {

    "technical-outages": [

        "outage",
        "service disruption",
        "service unavailable",
        "downtime",
        "technical glitch",
        "service interruption",
        "system failure",
        "service incident",
        "server outage",
        "service degradation",
        "service restored"

    ],

    "cybersecurity": [

        "cyberattack",
        "cybersecurity",
        "data breach",
        "ransomware",
        "malware",
        "vulnerability",
        "zero-day",
        "security patch",
        "phishing",
        "security flaw",
        "cve"

    ],

    "artificial-intelligence": [

        "artificial intelligence",
        "machine learning",
        "generative ai",
        "ai",
        "llm",
        "chatgpt",
        "openai",
        "gemini",
        "claude",
        "copilot",
        "deep learning",
        "ai agent"

    ],

    "software-updates": [

        "software update",
        "software release",
        "new version",
        "release notes",
        "changelog",
        "feature update",
        "bug fix",
        "microsoft word",
        "microsoft excel",
        "microsoft 365",
        "office 365",
        "windows update",
        "windows 11",
        "microsoft teams"

    ],

    "developer-tools": [

        "developer tools",
        "github",
        "gitlab",
        "vs code",
        "visual studio",
        "jetbrains",
        "intellij",
        "pycharm",
        "android studio",
        "debugger",
        "sdk",
        "code editor"

    ],

    "devops": [

        "devops",
        "devsecops",
        "docker",
        "kubernetes",
        "terraform",
        "jenkins",
        "ci/cd",
        "container",
        "continuous integration",
        "continuous deployment"

    ],

    "cloud-computing": [

        "cloud computing",
        "cloud infrastructure",
        "aws",
        "amazon web services",
        "azure",
        "google cloud",
        "serverless",
        "cloud platform",
        "cloud storage"

    ],

    "programming": [

        "python",
        "java",
        "javascript",
        "typescript",
        "react",
        "angular",
        "node.js",
        "rust",
        "golang",
        "c++",
        "kotlin",
        "swift",
        "programming language",
        "framework",
        "fastapi",
        "django",
        "spring boot",
        ".net"

    ],

    "software-engineering": [

        "software engineering",
        "software development",
        "software architecture",
        "system design",
        "software testing",
        "microservices",
        "backend development",
        "frontend development",
        "software developer",
        "api",
        "database",
        "distributed systems",
        "code quality",
        "software performance"

    ],

    "it-industry": [

        "it industry",
        "it services",
        "software industry",
        "tcs",
        "infosys",
        "wipro",
        "hcltech",
        "tech mahindra",
        "digital transformation"

    ],

    "company-news": [

        "microsoft",
        "google",
        "amazon",
        "apple",
        "meta",
        "ibm",
        "oracle",
        "salesforce",
        "acquisition",
        "merger",
        "company announcement",
        "partnership",
        "restructuring",
        "layoffs"

    ],

    "startups": [

        "startup",
        "startups",
        "venture capital",
        "seed funding",
        "series a",
        "funding round",
        "unicorn"

    ],

    "semiconductors": [

        "semiconductor",
        "microprocessor",
        "chip manufacturing",
        "nvidia",
        "amd",
        "intel",
        "gpu",
        "chipset"

    ],

    "space-technology": [

        "isro",
        "nasa",
        "spacex",
        "satellite",
        "space mission",
        "chandrayaan",
        "rocket launch"

    ],

    "robotics": [

        "robotics",
        "humanoid",
        "industrial robot",
        "robotic automation"

    ],

    "gadgets": [

        "laptop",
        "smartphone",
        "tablet",
        "smartwatch",
        "headphones",
        "gaming laptop",
        "mobile phone",
        "iphone",
        "wearable"

    ],

    "software": [

        "software",
        "application",
        "operating system",
        "desktop app",
        "mobile app",
        "enterprise software"

    ]

}


# ==========================================
# Keyword Matching
# ==========================================

def contains_keyword(text, keyword):

    pattern = (
        r"(?<!\w)"
        + re.escape(keyword)
        + r"(?!\w)"
    )

    return bool(
        re.search(pattern, text, re.IGNORECASE)
    )


# ==========================================
# Automatic News Categorization
# ==========================================

def categorize_news(
    title,
    description="",
    default_category="technology"
):

    title = title or ""
    description = description or ""

    scores = {}

    for category, keywords in CATEGORY_KEYWORDS.items():

        score = 0

        for keyword in keywords:

            if contains_keyword(title, keyword):

                score += 5

            if contains_keyword(description, keyword):

                score += 1

        scores[category] = score


    # Prioritize technical incidents in headlines

    for category in [
        "technical-outages",
        "cybersecurity"
    ]:

        if any(
            contains_keyword(title, keyword)
            for keyword in CATEGORY_KEYWORDS[category]
        ):

            return category


    # Select highest-scoring category

    best_category = max(
        scores,
        key=scores.get
    )

    if scores[best_category] > 0:

        return best_category

    return default_category
