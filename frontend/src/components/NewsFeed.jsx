
import { useEffect, useState } from "react";

import {
    RefreshCw,
    Newspaper,
    AlertCircle,
    LoaderCircle,
    ChevronLeft,
    ChevronRight
} from "lucide-react";

import NewsCard from "./NewsCard";


export default function NewsFeed({

    title = "Latest Technology News",

    fetchNews,

    query = "",

    limit = 18

}) {

    const [articles, setArticles] = useState([]);

    const [loading, setLoading] = useState(true);

    const [error, setError] = useState("");

    const [refresh, setRefresh] = useState(0);

    const [page, setPage] = useState(1);

    const [totalPages, setTotalPages] = useState(0);

    const [total, setTotal] = useState(0);

    const [lastChecked, setLastChecked] = useState(null);


    // Reset pagination when filters change

    useEffect(() => {

        setPage(1);

    }, [query, fetchNews]);


    // Automatic frontend refresh every 5 minutes

    useEffect(() => {

        const interval = setInterval(() => {

            setRefresh(value => value + 1);

        }, 5 * 60 * 1000);

        return () => clearInterval(interval);

    }, []);


    // Load news from backend

    useEffect(() => {

        const controller = new AbortController();

        let active = true;

        async function loadNews() {

            try {

                setLoading(true);

                setError("");

                const filters = Object.fromEntries(
                    new URLSearchParams(query)
                );

                const data = await fetchNews(

                    {
                        ...filters,
                        page,
                        limit
                    },

                    controller.signal

                );

                if (!active) return;

                setArticles(
                    Array.isArray(data.articles)
                        ? data.articles
                        : []
                );

                setTotal(data.total || 0);

                setTotalPages(data.total_pages || 0);

                setLastChecked(new Date());

            } catch (err) {

                if (!active || controller.signal.aborted) {
                    return;
                }

                setError(
                    "Unable to load news. Check whether the backend and MongoDB are running."
                );

            } finally {

                if (active) {
                    setLoading(false);
                }

            }

        }

        loadNews();

        return () => {

            active = false;

            controller.abort();

        };

    }, [fetchNews, query, page, limit, refresh]);


    return (

        <section id="latest-news" className="
            max-w-7xl mx-auto
            px-4 py-6
        ">

            {/* Section Heading */}

            <div className="
                flex flex-wrap items-center
                justify-between gap-4 mb-6
            ">

                <div>

                    <h1 className="
                        text-2xl md:text-3xl
                        font-bold text-slate-900
                    ">

                        {title}

                    </h1>

                    <p className="
                        text-sm text-slate-500 mt-2
                    ">

                        {total} articles available

                    </p>

                    {lastChecked && (

                        <p className="
                            text-xs text-slate-400 mt-1
                        ">

                            Last checked:{" "}

                            {lastChecked.toLocaleTimeString(
                                "en-IN",
                                {
                                    timeZone: "Asia/Kolkata",
                                    hour: "2-digit",
                                    minute: "2-digit"
                                }
                            )} IST

                        </p>

                    )}

                </div>

                <button

                    type="button"

                    onClick={() =>
                        setRefresh(value => value + 1)
                    }

                    disabled={loading}

                    className="
                        flex items-center gap-2
                        bg-blue-600 text-white
                        px-4 py-2 rounded-lg
                        hover:bg-blue-700
                        disabled:opacity-50
                    "

                >

                    <RefreshCw

                        size={17}

                        className={
                            loading ? "animate-spin" : ""
                        }

                    />

                    Refresh News

                </button>

            </div>


            {/* Loading */}

            {loading && articles.length === 0 && (

                <div className="
                    py-24 flex flex-col
                    items-center justify-center
                ">

                    <LoaderCircle
                        size={36}
                        className="animate-spin text-blue-600"
                    />

                    <p className="text-slate-500 mt-4">
                        Loading published news...
                    </p>

                </div>

            )}


            {/* Error */}

            {error && (

                <div className="
                    bg-red-50 border border-red-200
                    rounded-lg p-5 mb-6
                    flex items-center gap-3
                    text-red-700
                ">

                    <AlertCircle size={22} />

                    {error}

                </div>

            )}


            {/* Empty News */}

            {!loading && !error && articles.length === 0 && (

                <div className="
                    bg-white border border-slate-200
                    rounded-xl py-20
                    flex flex-col items-center
                ">

                    <Newspaper
                        size={48}
                        className="text-slate-400"
                    />

                    <h2 className="
                        text-lg font-semibold mt-4
                    ">

                        No articles available

                    </h2>

                    <p className="
                        text-slate-500 text-sm mt-2
                    ">

                        No published articles match these filters.

                    </p>

                </div>

            )}


            {/* News Cards */}

            {articles.length > 0 && (

                <>

                    <div className="
                        grid grid-cols-1
                        md:grid-cols-2
                        xl:grid-cols-3
                        gap-6
                    ">

                        {articles.map((article, index) => (

                            <NewsCard

                                key={
                                    article.url ||
                                    `${article.title}-${index}`
                                }

                                article={article}

                            />

                        ))}

                    </div>


                    {/* Pagination */}

                    {totalPages > 1 && (

                        <div className="
                            flex items-center justify-center
                            gap-4 mt-8
                        ">

                            <button

                                disabled={page <= 1 || loading}

                                onClick={() => {

                                    setPage(value => value - 1);

                                    window.scrollTo({
                                        top: 0,
                                        behavior: "smooth"
                                    });

                                }}

                                className="
                                    flex items-center gap-1
                                    border border-slate-200
                                    bg-white px-4 py-2
                                    rounded-lg
                                    disabled:opacity-40
                                "

                            >

                                <ChevronLeft size={18} />

                                Previous

                            </button>

                            <span className="
                                text-sm text-slate-600
                            ">

                                Page {page} of {totalPages}

                            </span>

                            <button

                                disabled={
                                    page >= totalPages || loading
                                }

                                onClick={() => {

                                    setPage(value => value + 1);

                                    window.scrollTo({
                                        top: 0,
                                        behavior: "smooth"
                                    });

                                }}

                                className="
                                    flex items-center gap-1
                                    border border-slate-200
                                    bg-white px-4 py-2
                                    rounded-lg
                                    disabled:opacity-40
                                "

                            >

                                Next

                                <ChevronRight size={18} />

                            </button>

                        </div>

                    )}

                </>

            )}

        </section>

    );

}
