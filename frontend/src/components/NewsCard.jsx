
import { useState } from "react";

import {
    Newspaper,
    ExternalLink,
    Clock,
    CalendarDays,
    Globe,
    MapPin,
    ShieldCheck,
    Play,
    Video,
    Building2
} from "lucide-react";

import BookmarkButton from "./BookmarkButton";

import {
    formatDate,
    formatTime,
    timeAgo,
    isLatest24Hours
} from "../utils/formatDate";


function formatCategory(category) {

    return (category || "technology")
        .split("-")
        .map(word =>
            word.charAt(0).toUpperCase() + word.slice(1)
        )
        .join(" ");

}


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


const categoryColors = {

    "technical-outages":
        "bg-red-100 text-red-700",

    "cybersecurity":
        "bg-orange-100 text-orange-700",

    "software-updates":
        "bg-blue-100 text-blue-700",

    "software-engineering":
        "bg-indigo-100 text-indigo-700",

    "developer-tools":
        "bg-violet-100 text-violet-700",

    "artificial-intelligence":
        "bg-purple-100 text-purple-700",

    "cloud-computing":
        "bg-cyan-100 text-cyan-700",

    "company-news":
        "bg-emerald-100 text-emerald-700",

    "programming":
        "bg-teal-100 text-teal-700"

};


export default function NewsCard({ article, news }) {

    const item = article || news || {};

    const [playing, setPlaying] = useState(false);

    const [imageError, setImageError] = useState(false);

    const videoId = item.video?.video_id;

    const hasVideo = (
        typeof videoId === "string" &&
        /^[A-Za-z0-9_-]{11}$/.test(videoId)
    );

    const articleUrl = safeUrl(item.url);

    const imageUrl = safeUrl(item.image_url);

    const latest = isLatest24Hours(item.published_at);

    const categoryStyle =
        categoryColors[item.category] ||
        "bg-slate-100 text-slate-700";


    return (

        <article className="
            bg-white border border-slate-200
            rounded-xl overflow-hidden
            shadow-sm hover:shadow-lg
            transition-shadow flex flex-col h-full
        ">

            {/* Article Image or Video */}

            <div className="
                relative aspect-video
                bg-slate-100 overflow-hidden
            ">

                {playing && hasVideo ? (

                    <iframe
                        className="w-full h-full"
                        src={`https://www.youtube-nocookie.com/embed/${videoId}?autoplay=1`}
                        title={item.title || "Technology video"}
                        allow="autoplay; encrypted-media; picture-in-picture; fullscreen"
                        referrerPolicy="strict-origin-when-cross-origin"
                        allowFullScreen
                    />

                ) : (

                    <>

                        {imageUrl && !imageError ? (

                            <img
                                src={imageUrl}
                                alt={item.title || "News image"}
                                loading="lazy"
                                onError={() => setImageError(true)}
                                className="w-full h-full object-cover"
                            />

                        ) : hasVideo ? (

                            <img
                                src={`https://i.ytimg.com/vi/${videoId}/hqdefault.jpg`}
                                alt="Publisher video thumbnail"
                                loading="lazy"
                                className="w-full h-full object-cover"
                            />

                        ) : (

                            <div className="
                                w-full h-full flex
                                items-center justify-center
                            ">

                                <Newspaper
                                    size={48}
                                    className="text-slate-400"
                                />

                            </div>

                        )}

                        {hasVideo && (

                            <button
                                type="button"
                                onClick={() => setPlaying(true)}
                                aria-label="Play related video"
                                className="
                                    absolute inset-0
                                    flex items-center justify-center
                                    bg-black/20 hover:bg-black/40
                                    transition
                                "
                            >

                                <span className="
                                    bg-red-600 text-white
                                    rounded-full p-4 shadow-lg
                                ">

                                    <Play
                                        size={28}
                                        fill="currentColor"
                                    />

                                </span>

                            </button>

                        )}

                        {latest && (

                            <span className="
                                absolute top-3 left-3
                                bg-blue-600 text-white
                                px-3 py-1 rounded-full
                                text-xs font-semibold
                            ">

                                Latest 24h

                            </span>

                        )}

                    </>

                )}

            </div>


            {/* Article Content */}

            <div className="p-5 flex flex-col flex-1">

                <div className="flex flex-wrap gap-2 mb-3">

                    <span className={`
                        ${categoryStyle}
                        text-xs font-semibold
                        px-3 py-1 rounded-full
                    `}>

                        {formatCategory(item.category)}

                    </span>

                    <span className="
                        flex items-center gap-1
                        bg-slate-100 text-slate-600
                        text-xs px-3 py-1 rounded-full
                    ">

                        {item.region === "india"
                            ? <MapPin size={12} />
                            : <Globe size={12} />}

                        {item.region === "india"
                            ? "India"
                            : "Global"}

                    </span>

                </div>


                {/* Company */}

                {item.company && (

                    <div className="
                        flex items-center gap-2
                        text-sm font-semibold
                        text-blue-700 mb-2
                    ">

                        <Building2 size={15} />

                        {item.company}

                    </div>

                )}


                {/* Headline */}

                <h2 className="
                    text-lg font-bold text-slate-900
                    leading-snug mb-3
                ">

                    {item.title}

                </h2>


                {/* Description */}

                <p className="
                    text-sm text-slate-600
                    leading-relaxed line-clamp-4 mb-4
                ">

                    {item.description ||
                        "Read the original article for details."}

                </p>


                {/* Publication Date and Time */}

                <div className="
                    space-y-2 text-xs
                    text-slate-500 mb-4
                ">

                    <div className="flex items-center gap-2">

                        <CalendarDays size={14} />

                        {formatDate(item.published_at)}

                    </div>

                    <div className="flex items-center gap-2">

                        <Clock size={14} />

                        {formatTime(item.published_at)}

                        <span>•</span>

                        {timeAgo(item.published_at)}

                    </div>

                </div>


                {/* Publisher */}

                <div className="
                    flex flex-wrap items-center
                    gap-2 text-sm mb-4
                ">

                    <span className="font-semibold text-slate-700">

                        {item.source || "Publisher unavailable"}

                    </span>

                    {item.official_source && (

                        <span className="
                            flex items-center gap-1
                            text-green-700 text-xs
                        ">

                            <ShieldCheck size={14} />

                            Official publisher

                        </span>

                    )}

                </div>


                {/* Video Link */}

                {hasVideo && (

                    <a
                        href={`https://www.youtube.com/watch?v=${videoId}`}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="
                            flex items-center gap-2
                            text-red-600 text-sm
                            font-medium mb-4
                        "
                    >

                        <Video size={16} />

                        Watch on YouTube

                    </a>

                )}


                {/* Read Article and Bookmark */}

                <div className="
                    mt-auto pt-4
                    border-t border-slate-100
                    flex flex-wrap items-center
                    justify-between gap-3
                ">

                    {articleUrl ? (

                        <a
                            href={articleUrl}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="
                                flex items-center gap-2
                                text-blue-600 hover:text-blue-800
                                text-sm font-semibold
                            "
                        >

                            Read Original Article

                            <ExternalLink size={15} />

                        </a>

                    ) : (

                        <span className="text-sm text-slate-500">

                            Link unavailable

                        </span>

                    )}

                    <BookmarkButton article={item} />

                </div>

            </div>

        </article>

    );

}
