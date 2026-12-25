
import {
    BrowserRouter,
    Routes,
    Route,
    Link
} from "react-router-dom";

import {
    BookmarkProvider
} from "./context/BookmarkContext";

import Navbar from "./components/Navbar";

import Home from "./pages/Home";
import Global from "./pages/Global";
import India from "./pages/India";
import Trending from "./pages/Trending";
import Search from "./pages/Search";
import Videos from "./pages/Videos";
import History from "./pages/History";
import Archive from "./pages/Archive";
import Bookmarks from "./pages/Bookmarks";


export default function App() {

    return (

        <BrowserRouter>

            <BookmarkProvider>

                <div className="
                    min-h-screen flex flex-col
                    bg-slate-50 text-slate-900
                ">

                    <Navbar />

                    <main className="flex-1">

                        <Routes>

                            <Route path="/" element={<Home />} />

                            <Route
                                path="/global"
                                element={<Global />}
                            />

                            <Route
                                path="/india"
                                element={<India />}
                            />

                            <Route
                                path="/trending"
                                element={<Trending />}
                            />

                            <Route
                                path="/search"
                                element={<Search />}
                            />

                            <Route
                                path="/videos"
                                element={<Videos />}
                            />

                            <Route
                                path="/history"
                                element={<History />}
                            />

                            <Route
                                path="/archive"
                                element={<Archive />}
                            />

                            <Route
                                path="/bookmarks"
                                element={<Bookmarks />}
                            />

                            <Route

                                path="*"

                                element={

                                    <div className="
                                        text-center py-24
                                    ">

                                        <h1 className="
                                            text-5xl font-bold
                                            text-blue-600
                                        ">

                                            404

                                        </h1>

                                        <p className="
                                            text-slate-500 mt-4
                                        ">

                                            Page not found

                                        </p>

                                        <Link
                                            to="/"
                                            className="
                                                inline-block mt-6
                                                text-blue-600
                                                font-semibold
                                            "
                                        >

                                            Return to Homepage

                                        </Link>

                                    </div>

                                }

                            />

                        </Routes>

                    </main>


                    <footer className="
                        bg-slate-950 text-white
                        py-8 mt-10
                    ">

                        <div className="
                            max-w-7xl mx-auto px-4
                        ">

                            <h2 className="text-xl font-bold">

                                <span className="text-blue-500">

                                    Tech

                                </span>

                                Pulse

                            </h2>

                            <p className="
                                text-sm text-slate-400 mt-2
                            ">

                                Global and Indian Technology
                                News Platform

                            </p>

                            <p className="
                                text-xs text-slate-500 mt-4
                            ">

                                © {new Date().getFullYear()}
                                {" "}TechPulse.
                                All rights reserved.

                            </p>

                        </div>

                    </footer>

                </div>

            </BookmarkProvider>

        </BrowserRouter>

    );

}
