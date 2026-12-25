
import { useEffect, useState } from "react";

import {
    ChevronLeft,
    ChevronRight,
    ArrowUpRight,
    Pause,
    Play,
    Newspaper,
    Clock,
    RefreshCw
} from "lucide-react";

import { getSoftwareNews } from "../services/api";
import { formatDateTime } from "../utils/formatDate";


const SLIDE_INTERVAL = 6000;
const MAX_SLIDES = 5;


function safeUrl(value) {
    try {
        const url = new URL(value);

        return ["http:", "https:"].includes(url.protocol)
            ? url.href
            : null;

    } catch {
        return null;
    }
}


function formatCategory(value) {

    return (value || "Technology")
        .replaceAll("-", " ")
        .replace(/\b\w/g, letter => letter.toUpperCase());

}


function FeaturedPoster({ article }) {

    const [imageError, setImageError] = useState(false);

    const imageUrl = safeUrl(article.image_url);
    const articleUrl = safeUrl(article.url);

    return (

        <a
            href={articleUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="featured-poster block"
        >

            {/* Poster Background */}

            {imageUrl && !imageError ? (

                <img
                    src={imageUrl}
                    alt={article.title}
                    onError={() => setImageError(true)}
                    className="
                        absolute inset-0
                        w-full h-full object-cover
                    "
                />

            ) : (

                <div className="
                    absolute inset-0
                    bg-gradient-to-br
                    from-slate-950
                    via-blue-950
                    to-slate-800
                    flex items-center justify-center
                ">

                    <Newspaper
                        size={140}
                        className="text-white/10"
                    />

                </div>

            )}


            {/* Dark Overlay */}

            <div className="
                absolute inset-0
                bg-gradient-to-t
                from-black/95
                via-black/55
                to-black/10
            " />


            {/* News Content */}

            <div className="
                absolute bottom-0 left-0 right-0
                p-6 md:p-10
                pb-16 md:pb-20
                text-white
            ">

                <div className="flex flex-wrap gap-2 mb-4">

                    <span className="
                        bg-blue-600
                        px-3 py-1 rounded-md
                        text-xs font-semibold
                    ">

                        {formatCategory(article.category)}

                    </span>

                    {article.company && (

                        <span className="
                            bg-white/15
                            px-3 py-1 rounded-md
                            text-xs font-semibold
                        ">

                            {article.company}

                        </span>

                    )}

                </div>


                <h2 className="
                    text-xl sm:text-3xl
                    lg:text-4xl font-bold
                    leading-tight
                    max-w-4xl
                    line-clamp-3
                    mb-3
                ">

                    {article.title}

                </h2>


                <p className="
                    hidden sm:block
                    text-slate-200
                    text-sm md:text-base
                    max-w-3xl
                    line-clamp-2 mb-4
                ">

                    {article.description}

                </p>


                <div className="
                    flex flex-wrap items-center
                    gap-3 text-xs md:text-sm
                    text-slate-200
                ">

                    <span className="font-semibold">

                        {article.source}

                    </span>

                    <span className="flex items-center gap-2">

                        <Clock size={14} />

                        {formatDateTime(article.published_at)}

                    </span>

                </div>


                <span className="
                    inline-flex items-center
                    gap-2 mt-4
                    font-semibold text-sm
                    text-blue-300
                ">

                    Read Full News

                    <ArrowUpRight size={18} />

                </span>

            </div>

        </a>

    );

}


export default function FeaturedSlider() {

    const [articles, setArticles] = useState([]);
    const [current, setCurrent] = useState(0);
    const [paused, setPaused] = useState(false);
    const [hovered, setHovered] = useState(false);
    const [focused, setFocused] = useState(false);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");
    const [refresh, setRefresh] = useState(0);


    // Retrieve important and recent news

    useEffect(() => {

        const controller = new AbortController();

        async function loadFeaturedNews() {

            try {

                setLoading(true);
                setError("");

                const data = await getSoftwareNews(
                    {
                        days: 2,
                        limit: 30
                    },
                    controller.signal
                );

                if (controller.signal.aborted) return;

                const news = Array.isArray(data.articles)
                    ? data.articles
                    : [];

                const seen = new Set();

                const selected = news.filter(article => {

                    const url = safeUrl(article.url);

                    if (!url || !article.title) {
                        return false;
                    }

                    const date = new Date(article.published_at);

                    const age = Date.now() - date.getTime();

                    if (
                        !article.published_at ||
                        !Number.isFinite(age) ||
                        age < 0 ||
                        age > 48 * 60 * 60 * 1000
                    ) {
                        return false;
                    }

                    const key = article.title
                        .trim()
                        .toLowerCase();

                    if (seen.has(key)) {
                        return false;
                    }

                    seen.add(key);

                    return true;

                }).slice(0, MAX_SLIDES);

                setArticles(selected);
                setCurrent(0);

            } catch (err) {

                if (!controller.signal.aborted) {

                    setError(
                        "Featured news is temporarily unavailable."
                    );

                }

            } finally {

                if (!controller.signal.aborted) {
                    setLoading(false);
                }

            }

        }

        loadFeaturedNews();

        return () => controller.abort();

    }, [refresh]);


    // Refresh featured news every five minutes

    useEffect(() => {

        const timer = setInterval(() => {

            setRefresh(value => value + 1);

        }, 5 * 60 * 1000);

        return () => clearInterval(timer);

    }, []);


    // Respect reduced-motion preference

    useEffect(() => {

        if (
            window.matchMedia(
                "(prefers-reduced-motion: reduce)"
            ).matches
        ) {
            setPaused(true);
        }

    }, []);


    // Automatic sliding

    useEffect(() => {

        if (
            paused ||
            hovered ||
            focused ||
            articles.length <= 1
        ) {
            return;
        }

        const timer = setInterval(() => {

            setCurrent(index =>
                (index + 1) % articles.length
            );

        }, SLIDE_INTERVAL);

        return () => clearInterval(timer);

    }, [articles.length, paused, hovered, focused, current]);


    function nextSlide() {

        setCurrent(index =>
            (index + 1) % articles.length
        );

    }


    function previousSlide() {

        setCurrent(index =>
            (index - 1 + articles.length) %
            articles.length
        );

    }


    if (loading && articles.length === 0) {

        return (

            <div className="
                max-w-7xl mx-auto px-4 pt-6
            ">

                <div className="
                    h-72 md:h-96
                    bg-slate-200
                    animate-pulse rounded-2xl
                " />

            </div>

        );

    }


    if (articles.length === 0) {

        return (

            <div className="max-w-7xl mx-auto px-4 pt-6">

                <div className="
                    bg-white border border-slate-200
                    rounded-xl p-5
                    flex items-center justify-between gap-4
                ">

                    <p className="text-sm text-slate-600">

                        {error ||
                            "No featured news from the last 48 hours."}

                    </p>

                    <button
                        onClick={() =>
                            setRefresh(value => value + 1)
                        }
                        className="text-blue-600 flex gap-2"
                    >

                        <RefreshCw size={16} />

                        Retry

                    </button>

                </div>

            </div>

        );

    }


    const article = articles[current] || articles[0];


    return (

        <section
            className="max-w-7xl mx-auto px-4 pt-6"
            aria-label="Featured technology news"
        >

            {/* Section Heading */}

            <div className="
                flex items-center justify-between
                gap-3 mb-4
            ">

                <div className="flex items-center gap-3">

                    <span className="
                        w-1 h-7 bg-blue-600 rounded-full
                    " />

                    <h1 className="
                        text-xl md:text-2xl
                        font-bold text-slate-900
                    ">

                        Top News

                    </h1>

                </div>

                <span className="text-sm text-slate-500">

                    {current + 1} / {articles.length}

                </span>

            </div>

            {error && (

                <p className="text-sm text-amber-700 mb-2">

                    Showing previously loaded stories.
                    Latest refresh failed.

                </p>

            )}


            {/* Main Slider */}

            <div
                className="
                    relative overflow-hidden
                    rounded-2xl shadow-lg bg-slate-950
                "
                onMouseEnter={() => setHovered(true)}
                onMouseLeave={() => setHovered(false)}
                onFocusCapture={() => setFocused(true)}
                onBlurCapture={event => {
                    if (
                        !event.currentTarget.contains(
                            event.relatedTarget
                        )
                    ) {
                        setFocused(false);
                    }
                }}
            >

                <FeaturedPoster
                    key={article.url}
                    article={article}
                />


                {/* Previous and Next Controls */}

                {articles.length > 1 && (

                    <>

                        <button
                            type="button"
                            onClick={previousSlide}
                            aria-label="Previous story"
                            className="
                                absolute left-3 top-1/2
                                -translate-y-1/2
                                bg-black/50 hover:bg-black/80
                                text-white p-2 rounded-full
                                transition
                            "
                        >

                            <ChevronLeft size={24} />

                        </button>


                        <button
                            type="button"
                            onClick={nextSlide}
                            aria-label="Next story"
                            className="
                                absolute right-3 top-1/2
                                -translate-y-1/2
                                bg-black/50 hover:bg-black/80
                                text-white p-2 rounded-full
                                transition
                            "
                        >

                            <ChevronRight size={24} />

                        </button>

                    </>

                )}


                {/* Slide Indicators */}

                <div className="
                    absolute bottom-5 left-1/2
                    -translate-x-1/2
                    flex items-center gap-2
                ">

                    {articles.map((item, index) => (

                        <button
                            key={item.url}
                            type="button"
                            onClick={() => setCurrent(index)}
                            aria-label={`Show story ${index + 1}`}
                            aria-current={index === current}
                            className={`
                                h-2.5 rounded-full
                                transition-all duration-300
                                ${index === current
                                    ? "w-8 bg-blue-500"
                                    : "w-2.5 bg-white/60"}
                            `}
                        />

                    ))}

                </div>


                {/* Pause and Play */}

                {articles.length > 1 && (

                    <button
                        type="button"
                        onClick={() => setPaused(value => !value)}
                        aria-label={
                            paused
                                ? "Resume slideshow"
                                : "Pause slideshow"
                        }
                        className="
                            absolute bottom-4 right-5
                            bg-black/50 text-white
                            p-2 rounded-full
                        "
                    >

                        {paused
                            ? <Play size={17} />
                            : <Pause size={17} />}

                    </button>

                )}

            </div>


            {/* Featured Story Thumbnails */}

            <div className="
                hidden md:grid
                grid-cols-5 gap-3 mt-4
            ">

                {articles.map((item, index) => (

                    <button
                        key={item.url}
                        type="button"
                        onClick={() => setCurrent(index)}
                        className={`
                            text-left rounded-xl
                            overflow-hidden border-2
                            bg-white transition
                            ${index === current
                                ? "border-blue-600"
                                : "border-slate-200"}
                        `}
                    >

                        <div className="
                            h-24 bg-slate-200
                            overflow-hidden
                            flex items-center justify-center
                        ">

                            {safeUrl(item.image_url) ? (

                                <img
                                    src={safeUrl(item.image_url)}
                                    alt=""
                                    loading="lazy"
                                    className="
                                        w-full h-full object-cover
                                    "
                                    onError={event => {
                                        event.currentTarget.style.display =
                                            "none";
                                    }}
                                />

                            ) : (

                                <Newspaper
                                    size={30}
                                    className="text-slate-400"
                                />

                            )}

                        </div>

                        <div className="p-3">

                            <p className="
                                text-xs text-blue-600
                                font-semibold mb-1
                            ">

                                {formatCategory(item.category)}

                            </p>

                            <h3 className="
                                text-xs font-semibold
                                text-slate-800 line-clamp-2
                            ">

                                {item.title}

                            </h3>

                        </div>

                    </button>

                ))}

            </div>

        </section>

    );

}
