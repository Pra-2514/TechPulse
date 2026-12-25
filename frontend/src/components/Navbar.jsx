
import {
    Link,
    useLocation
} from "react-router-dom";

import {
    Zap,
    Search,
    Bookmark,
    Home,
    Globe,
    MapPin,
    BrainCircuit,
    ShieldCheck,
    Rocket,
    Video,
    History,
    TrendingUp
} from "lucide-react";

import {
    useBookmarks
} from "../context/BookmarkContext";


const navItems = [

    {
        label: "Home",
        path: "/",
        icon: Home
    },

    {
        label: "World News",
        path: "/global",
        icon: Globe
    },

    {
        label: "India",
        path: "/india",
        icon: MapPin
    },

    {
        label: "AI",
        path: "/search?category=artificial-intelligence",
        icon: BrainCircuit
    },

    {
        label: "Cybersecurity",
        path: "/search?category=cybersecurity",
        icon: ShieldCheck
    },

    {
        label: "Startups",
        path: "/search?category=startups",
        icon: Rocket
    },

    {
        label: "Videos",
        path: "/videos",
        icon: Video
    },

    {
        label: "History",
        path: "/history",
        icon: History
    },

    {
        label: "Trending",
        path: "/trending",
        icon: TrendingUp
    }

];


export default function Navbar() {

    const location = useLocation();

    const { bookmarkCount } = useBookmarks();


    function isActive(path) {

        if (path === "/") {

            return location.pathname === "/";

        }

        if (path.includes("?")) {

            const [pathname, query] = path.split("?");

            const expected = new URLSearchParams(query);

            const current = new URLSearchParams(
                location.search
            );

            return (
                location.pathname === pathname &&
                current.get("category") ===
                    expected.get("category")
            );

        }

        return location.pathname === path ||
            location.pathname.startsWith(path + "/");

    }


    return (

        <header className="
            sticky top-0 z-50 shadow-md
        ">

            {/* Main Header */}

            <div className="bg-slate-950 text-white">

                <div className="
                    max-w-7xl mx-auto px-4
                    h-16 flex items-center
                    justify-between
                ">

                    <Link
                        to="/"
                        className="flex items-center gap-2"
                    >

                        <div className="
                            bg-blue-600 rounded-lg p-2
                        ">

                            <Zap size={24} />

                        </div>

                        <span className="
                            text-2xl font-bold
                        ">

                            <span className="text-blue-500">

                                Tech

                            </span>

                            Pulse

                        </span>

                    </Link>


                    <div className="flex items-center gap-4">

                        <Link

                            to="/search"

                            aria-label="Search news"

                            className="
                                p-2 hover:bg-slate-800
                                rounded-lg transition
                            "

                        >

                            <Search size={23} />

                        </Link>


                        {/* Bookmark Icon and Count */}

                        <Link

                            to="/bookmarks"

                            aria-label={
                                `Saved bookmarks: ${bookmarkCount}`
                            }

                            title="Saved Bookmarks"

                            className={`
                                relative p-2 rounded-lg
                                hover:bg-slate-800 transition

                                ${location.pathname === "/bookmarks"
                                    ? "text-blue-400"
                                    : "text-white"}
                            `}

                        >

                            <Bookmark size={23} />

                            {bookmarkCount > 0 && (

                                <span className="
                                    absolute -top-1 -right-1
                                    bg-blue-600 text-white
                                    min-w-5 h-5 px-1
                                    rounded-full
                                    text-xs font-bold
                                    flex items-center justify-center
                                ">

                                    {bookmarkCount > 99
                                        ? "99+"
                                        : bookmarkCount}

                                </span>

                            )}

                        </Link>

                    </div>

                </div>

            </div>


            {/* Navigation Menu */}

            <div className="bg-slate-800">

                <nav className="
                    max-w-7xl mx-auto px-4
                    flex items-center gap-1
                    overflow-x-auto
                ">

                    {navItems.map(item => {

                        const Icon = item.icon;

                        const active = isActive(item.path);

                        return (

                            <Link

                                key={item.path}

                                to={item.path}

                                aria-current={
                                    active ? "page" : undefined
                                }

                                className={`
                                    flex items-center gap-2
                                    px-4 py-3
                                    whitespace-nowrap
                                    text-sm font-medium
                                    border-b-2 transition

                                    ${active
                                        ? "border-blue-500 text-blue-400 bg-slate-700"
                                        : "border-transparent text-slate-200 hover:bg-slate-700"}
                                `}

                            >

                                <Icon size={17} />

                                {item.label}

                            </Link>

                        );

                    })}

                </nav>

            </div>

        </header>

    );

}
