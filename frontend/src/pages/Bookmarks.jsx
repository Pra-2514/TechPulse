
import { useState } from "react";

import { Link } from "react-router-dom";

import {
    Bookmark,
    Search,
    Trash2,
    ArrowLeft,
    AlertCircle
} from "lucide-react";

import NewsCard from "../components/NewsCard";

import {
    useBookmarks
} from "../context/BookmarkContext";


export default function Bookmarks() {

    const {
        bookmarks,
        bookmarkCount,
        clearBookmarks,
        storageError
    } = useBookmarks();

    const [search, setSearch] = useState("");

    const [region, setRegion] = useState("");

    const [sort, setSort] = useState("recent");


    const filteredBookmarks = bookmarks

        .filter(article => {

            const keyword = search.trim().toLowerCase();

            const text = [
                article.title,
                article.description,
                article.source,
                article.company,
                article.category
            ]
                .filter(Boolean)
                .join(" ")
                .toLowerCase();

            const matchesSearch = text.includes(keyword);

            const matchesRegion =
                !region || article.region === region;

            return matchesSearch && matchesRegion;

        })

        .sort((a, b) => {

            const first = new Date(a.saved_at).getTime() || 0;

            const second = new Date(b.saved_at).getTime() || 0;

            return sort === "recent"
                ? second - first
                : first - second;

        });


    function handleClearBookmarks() {

        const confirmed = window.confirm(
            "Remove all saved bookmarks?"
        );

        if (confirmed) {

            clearBookmarks();

        }

    }


    return (

        <main className="
            max-w-7xl mx-auto px-4 py-8
            min-h-screen
        ">

            {/* Page Heading */}

            <div className="
                flex flex-wrap items-center
                justify-between gap-4 mb-8
            ">

                <div>

                    <div className="flex items-center gap-3">

                        <div className="
                            bg-blue-100 text-blue-600
                            p-3 rounded-xl
                        ">

                            <Bookmark size={28} />

                        </div>

                        <h1 className="
                            text-2xl md:text-3xl
                            font-bold text-slate-900
                        ">

                            Saved Bookmarks

                        </h1>

                    </div>

                    <p className="text-slate-500 mt-3">

                        {bookmarkCount} saved articles

                    </p>

                </div>


                {bookmarkCount > 0 && (

                    <button

                        onClick={handleClearBookmarks}

                        className="
                            flex items-center gap-2
                            bg-red-50 text-red-600
                            border border-red-200
                            rounded-lg px-4 py-2
                            hover:bg-red-100
                        "

                    >

                        <Trash2 size={17} />

                        Clear All

                    </button>

                )}

            </div>


            {storageError && (

                <div className="
                    flex items-center gap-2
                    bg-amber-50 text-amber-800
                    border border-amber-200
                    rounded-lg p-4 mb-6
                ">

                    <AlertCircle size={20} />

                    Browser storage is unavailable.
                    Bookmarks may not survive a refresh.

                </div>

            )}


            {/* Search and Filters */}

            {bookmarkCount > 0 && (

                <div className="
                    bg-white border border-slate-200
                    rounded-xl p-4 mb-6
                    flex flex-col md:flex-row gap-3
                ">

                    <div className="relative flex-1">

                        <Search
                            size={18}
                            className="
                                absolute left-3 top-3
                                text-slate-400
                            "
                        />

                        <input

                            type="text"

                            placeholder="Search saved articles..."

                            value={search}

                            onChange={event =>
                                setSearch(event.target.value)
                            }

                            className="
                                w-full border border-slate-200
                                rounded-lg pl-10 pr-4 py-2.5
                                outline-none focus:border-blue-500
                            "

                        />

                    </div>


                    <select

                        aria-label="Filter region"

                        value={region}

                        onChange={event =>
                            setRegion(event.target.value)
                        }

                        className="
                            border border-slate-200
                            rounded-lg px-4 py-2.5
                        "

                    >

                        <option value="">All Regions</option>

                        <option value="global">World News</option>

                        <option value="india">India News</option>

                    </select>


                    <select

                        aria-label="Sort bookmarks"

                        value={sort}

                        onChange={event =>
                            setSort(event.target.value)
                        }

                        className="
                            border border-slate-200
                            rounded-lg px-4 py-2.5
                        "

                    >

                        <option value="recent">

                            Recently Saved

                        </option>

                        <option value="oldest">

                            Oldest Saved

                        </option>

                    </select>

                </div>

            )}


            {/* Empty Bookmark Page */}

            {bookmarkCount === 0 ? (

                <div className="
                    bg-white border border-slate-200
                    rounded-2xl py-24 px-6
                    flex flex-col items-center text-center
                ">

                    <div className="
                        bg-blue-50 text-blue-500
                        rounded-full p-6 mb-5
                    ">

                        <Bookmark size={48} />

                    </div>

                    <h2 className="
                        text-xl font-bold text-slate-900
                    ">

                        No Saved Bookmarks

                    </h2>

                    <p className="
                        text-slate-500 mt-3 max-w-md
                    ">

                        Save your favourite technology news
                        and read it whenever you want.

                    </p>

                    <Link

                        to="/"

                        className="
                            mt-6 flex items-center gap-2
                            bg-blue-600 hover:bg-blue-700
                            text-white rounded-lg px-5 py-3
                        "

                    >

                        <ArrowLeft size={18} />

                        Explore Latest News

                    </Link>

                </div>

            ) : filteredBookmarks.length === 0 ? (

                <div className="
                    bg-white border border-slate-200
                    rounded-xl p-12 text-center
                ">

                    <Search
                        size={36}
                        className="mx-auto text-slate-400 mb-4"
                    />

                    <h2 className="font-semibold">

                        No matching bookmarks

                    </h2>

                    <p className="text-slate-500 mt-2">

                        Try a different search or region.

                    </p>

                    <button
                        onClick={() => {
                            setSearch("");
                            setRegion("");
                        }}
                        className="text-blue-600 mt-4"
                    >

                        Reset Filters

                    </button>

                </div>

            ) : (

                <>

                    <p className="text-sm text-slate-500 mb-4">

                        Showing {filteredBookmarks.length}
                        {" "}saved articles

                    </p>

                    <div className="
                        grid grid-cols-1
                        md:grid-cols-2 xl:grid-cols-3
                        gap-6
                    ">

                        {filteredBookmarks.map(article => (

                            <NewsCard
                                key={article.url}
                                article={article}
                            />

                        ))}

                    </div>

                </>

            )}


            <p className="
                text-xs text-slate-400
                text-center mt-10
            ">

                Your bookmarks are stored locally
                in this browser.

            </p>

        </main>

    );

}
