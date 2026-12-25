
# ==========================================
# TechPulse News Sources
# ==========================================

NEWS_SOURCES = [

    # ======================================
    # MICROSOFT SOFTWARE NEWS
    # ======================================

    {
        "name": "Microsoft Developer Blog",
        "url": "https://devblogs.microsoft.com/feed/",
        "region": "global",
        "company": "Microsoft",
        "category": "software-engineering",
        "priority": 10
    },

    {
        "name": "Microsoft 365 Blog",
        "url": "https://www.microsoft.com/en-us/microsoft-365/blog/feed/",
        "region": "global",
        "company": "Microsoft",
        "category": "software",
        "priority": 10
    },

    {
        "name": "Microsoft Azure Blog",
        "url": "https://azure.microsoft.com/en-us/blog/feed/",
        "region": "global",
        "company": "Microsoft",
        "category": "cloud-computing",
        "priority": 10
    },

    {
        "name": "Microsoft .NET Blog",
        "url": "https://devblogs.microsoft.com/dotnet/feed/",
        "region": "global",
        "company": "Microsoft",
        "category": "programming",
        "priority": 10
    },

    {
        "name": "Microsoft Visual Studio Blog",
        "url": "https://devblogs.microsoft.com/visualstudio/feed/",
        "region": "global",
        "company": "Microsoft",
        "category": "developer-tools",
        "priority": 10
    },

    # ======================================
    # GOOGLE SOFTWARE NEWS
    # ======================================

    {
        "name": "Google Developers Blog",
        "url": "https://developers.googleblog.com/feeds/posts/default",
        "region": "global",
        "company": "Google",
        "category": "software-engineering",
        "priority": 10
    },

    {
        "name": "Google Cloud Blog",
        "url": "https://cloud.google.com/blog/rss/",
        "region": "global",
        "company": "Google",
        "category": "cloud-computing",
        "priority": 10
    },

    {
        "name": "Google Technology Blog",
        "url": "https://blog.google/rss/",
        "region": "global",
        "company": "Google",
        "category": "company-news",
        "priority": 9
    },

    # ======================================
    # AMAZON AND AWS
    # ======================================

    {
        "name": "AWS News Blog",
        "url": "https://aws.amazon.com/blogs/aws/feed/",
        "region": "global",
        "company": "Amazon",
        "category": "cloud-computing",
        "priority": 10
    },

    {
        "name": "AWS What's New",
        "url": "https://aws.amazon.com/about-aws/whats-new/recent/feed/",
        "region": "global",
        "company": "Amazon",
        "category": "cloud-computing",
        "priority": 10
    },

    # ======================================
    # GITHUB AND DEVELOPER TOOLS
    # ======================================

    {
        "name": "GitHub Blog",
        "url": "https://github.blog/feed/",
        "region": "global",
        "company": "GitHub",
        "category": "developer-tools",
        "priority": 10
    },

    {
        "name": "GitHub Changelog",
        "url": "https://github.blog/changelog/feed/",
        "region": "global",
        "company": "GitHub",
        "category": "software-updates",
        "priority": 10
    },

    {
        "name": "Docker Blog",
        "url": "https://www.docker.com/blog/feed/",
        "region": "global",
        "company": "Docker",
        "category": "devops",
        "priority": 9
    },

    {
        "name": "Kubernetes Blog",
        "url": "https://kubernetes.io/feed.xml",
        "region": "global",
        "company": None,
        "category": "devops",
        "priority": 9
    },

    {
        "name": "JetBrains Blog",
        "url": "https://blog.jetbrains.com/feed/",
        "region": "global",
        "company": "JetBrains",
        "category": "developer-tools",
        "priority": 9
    },

    # ======================================
    # PROGRAMMING LANGUAGES
    # ======================================

    {
        "name": "Python Insider",
        "url": "https://blog.python.org/feeds/posts/default",
        "region": "global",
        "company": None,
        "category": "programming",
        "priority": 9
    },

    {
        "name": "React Blog",
        "url": "https://react.dev/rss.xml",
        "region": "global",
        "company": None,
        "category": "programming",
        "priority": 9
    },

    # ======================================
    # SOFTWARE ENGINEERING
    # ======================================

    {
        "name": "InfoQ",
        "url": "https://www.infoq.com/feed/",
        "region": "global",
        "company": None,
        "category": "software-engineering",
        "priority": 10
    },

    {
        "name": "Stack Overflow Blog",
        "url": "https://stackoverflow.blog/feed/",
        "region": "global",
        "company": "Stack Overflow",
        "category": "software-engineering",
        "priority": 9
    },

    {
        "name": "Martin Fowler",
        "url": "https://martinfowler.com/feed.atom",
        "region": "global",
        "company": None,
        "category": "software-engineering",
        "priority": 9
    },

    # ======================================
    # ARTIFICIAL INTELLIGENCE
    # ======================================

    {
        "name": "OpenAI News",
        "url": "https://openai.com/news/rss.xml",
        "region": "global",
        "company": "OpenAI",
        "category": "artificial-intelligence",
        "priority": 10
    },

    {
        "name": "Hugging Face Blog",
        "url": "https://huggingface.co/blog/feed.xml",
        "region": "global",
        "company": "Hugging Face",
        "category": "artificial-intelligence",
        "priority": 9
    },

    # ======================================
    # COMPANY NEWS AND SOFTWARE INCIDENTS
    # ======================================

    {
        "name": "Microsoft Latest News",
        "url": "https://news.google.com/rss/search?q=Microsoft+software+when:7d&hl=en-US&gl=US&ceid=US:en",
        "region": "global",
        "company": "Microsoft",
        "category": "company-news",
        "priority": 10
    },

    {
        "name": "Microsoft 365 Latest Updates",
        "url": "https://news.google.com/rss/search?q=Microsoft+365+Word+Excel+Teams+when:7d&hl=en-US&gl=US&ceid=US:en",
        "region": "global",
        "company": "Microsoft",
        "category": "software-updates",
        "priority": 10
    },

    {
        "name": "Technology Service Outages",
        "url": "https://news.google.com/rss/search?q=software+outage+Microsoft+AWS+Google+GitHub+when:7d&hl=en-US&gl=US&ceid=US:en",
        "region": "global",
        "company": None,
        "category": "technical-outages",
        "priority": 10
    },

    {
        "name": "Software Engineering News",
        "url": "https://news.google.com/rss/search?q=software+engineering+developer+tools+when:7d&hl=en-US&gl=US&ceid=US:en",
        "region": "global",
        "company": None,
        "category": "software-engineering",
        "priority": 10
    },

    # ======================================
    # CYBERSECURITY
    # ======================================

    {
        "name": "The Hacker News",
        "url": "https://feeds.feedburner.com/TheHackersNews",
        "region": "global",
        "company": None,
        "category": "cybersecurity",
        "priority": 9
    },

    {
        "name": "BleepingComputer",
        "url": "https://www.bleepingcomputer.com/feed/",
        "region": "global",
        "company": None,
        "category": "cybersecurity",
        "priority": 9
    },

    # ======================================
    # GENERAL TECHNOLOGY AND HARDWARE
    # ======================================

    {
        "name": "TechCrunch",
        "url": "https://techcrunch.com/feed/",
        "region": "global",
        "company": None,
        "category": "technology",
        "priority": 7
    },

    {
        "name": "The Verge",
        "url": "https://www.theverge.com/rss/index.xml",
        "region": "global",
        "company": None,
        "category": "technology",
        "priority": 5
    },

    {
        "name": "Ars Technica",
        "url": "https://feeds.arstechnica.com/arstechnica/index",
        "region": "global",
        "company": None,
        "category": "technology",
        "priority": 7
    },

    {
        "name": "Wired",
        "url": "https://www.wired.com/feed/rss",
        "region": "global",
        "company": None,
        "category": "technology",
        "priority": 6
    },

    # ======================================
    # INDIAN SOFTWARE AND IT INDUSTRY
    # ======================================

    {
        "name": "ETtech",
        "url": "https://economictimes.indiatimes.com/tech/rssfeeds/13357270.cms",
        "region": "india",
        "company": None,
        "category": "it-industry",
        "priority": 9
    },

    {
        "name": "Indian IT Industry News",
        "url": "https://news.google.com/rss/search?q=Indian+IT+industry+software+when:7d&hl=en-IN&gl=IN&ceid=IN:en",
        "region": "india",
        "company": None,
        "category": "it-industry",
        "priority": 10
    },

    {
        "name": "TCS Latest News",
        "url": "https://news.google.com/rss/search?q=TCS+technology+software+when:7d&hl=en-IN&gl=IN&ceid=IN:en",
        "region": "india",
        "company": "TCS",
        "category": "company-news",
        "priority": 9
    },

    {
        "name": "Infosys Latest News",
        "url": "https://news.google.com/rss/search?q=Infosys+technology+when:7d&hl=en-IN&gl=IN&ceid=IN:en",
        "region": "india",
        "company": "Infosys",
        "category": "company-news",
        "priority": 9
    },

    {
        "name": "Wipro Latest News",
        "url": "https://news.google.com/rss/search?q=Wipro+software+when:7d&hl=en-IN&gl=IN&ceid=IN:en",
        "region": "india",
        "company": "Wipro",
        "category": "company-news",
        "priority": 9
    },

    {
        "name": "HCLTech Latest News",
        "url": "https://news.google.com/rss/search?q=HCLTech+technology+when:7d&hl=en-IN&gl=IN&ceid=IN:en",
        "region": "india",
        "company": "HCLTech",
        "category": "company-news",
        "priority": 9
    },

    {
        "name": "Indian Technology News",
        "url": "https://news.google.com/rss/search?q=India+technology+when:7d&hl=en-IN&gl=IN&ceid=IN:en",
        "region": "india",
        "company": None,
        "category": "technology",
        "priority": 7
    }

]
