
import { Link } from "react-router-dom";

import {
    Code2,
    BrainCircuit,
    Cloud,
    ShieldCheck,
    Building2,
    Terminal,
    ArrowRight,
    MapPin,
    Globe,
    Video
} from "lucide-react";

import FeaturedSlider from "../components/FeaturedSlider";
import NewsFeed from "../components/NewsFeed";

import {
    getSoftwareNews,
    getOfficialNews
} from "../services/api";


const categories = [

    {
        name: "Software Engineering",
        category: "software-engineering",
        icon: Code2
    },
    {
        name: "Artificial Intelligence",
        category: "artificial-intelligence",
        icon: BrainCircuit
    },
    {
        name: "Developer Tools",
        category: "developer-tools",
        icon: Terminal
    },
    {
        name: "Cloud Computing",
        category: "cloud-computing",
        icon: Cloud
    },
    {
        name: "Cybersecurity",
        category: "cybersecurity",
        icon: ShieldCheck
    },
    {
        name: "Company News",
        category: "company-news",
        icon: Building2
    }

];


export default function Home() {

    return (

        <div className="min-h-screen bg-slate-50">


            {/* Section 1: Featured News Posters */}

            <FeaturedSlider />


            {/* Section 2: Technology Categories */}

            <section className="
                max-w-7xl mx-auto px-4 pt-8 pb-4
            ">

                <h2 className="
                    text-xl font-bold
                    text-slate-900 mb-4
                ">

                    Explore Technology

                </h2>

                <div className="
                    grid grid-cols-2
                    sm:grid-cols-3 lg:grid-cols-6
                    gap-3
                ">

                    {categories.map(category => {

                        const Icon = category.icon;

                        return (

                            <Link
                                key={category.category}
                                to={`/search?category=${category.category}`}
                                className="
                                    bg-white border border-slate-200
                                    rounded-xl p-4
                                    hover:border-blue-500
                                    hover:shadow-md
                                    hover:-translate-y-1
                                    transition-all
                                    flex flex-col items-center
                                    text-center gap-3
                                "
                            >

                                <div className="
                                    bg-blue-50 text-blue-600
                                    p-3 rounded-xl
                                ">

                                    <Icon size={25} />

                                </div>

                                <span className="
                                    text-sm font-semibold
                                    text-slate-800
                                ">

                                    {category.name}

                                </span>

                            </Link>

                        );

                    })}

                </div>

            </section>


            {/* Section 3: Latest Software News */}

            <NewsFeed

                title="Latest Software & Technology News"

                fetchNews={getSoftwareNews}

                query="days=7"

                limit={12}

            />


            {/* Section 4: Regional News Navigation */}

            <section className="
                max-w-7xl mx-auto px-4 py-6
            ">

                <h2 className="
                    text-xl font-bold text-slate-900 mb-4
                ">

                    Explore More News

                </h2>

                <div className="
                    grid grid-cols-1 md:grid-cols-3 gap-4
                ">

                    <Link
                        to="/global"
                        className="
                            bg-white border border-slate-200
                            rounded-xl p-5
                            hover:border-blue-500
                            hover:shadow-md transition
                        "
                    >

                        <Globe
                            size={30}
                            className="text-blue-600 mb-3"
                        />

                        <h3 className="font-bold text-lg">

                            World Technology News

                        </h3>

                        <p className="
                            text-sm text-slate-500 mt-2 mb-4
                        ">

                            Global software, technology companies
                            and research developments.

                        </p>

                        <span className="
                            flex items-center gap-2
                            text-blue-600 text-sm font-semibold
                        ">

                            Explore World News

                            <ArrowRight size={16} />

                        </span>

                    </Link>


                    <Link
                        to="/india"
                        className="
                            bg-white border border-slate-200
                            rounded-xl p-5
                            hover:border-blue-500
                            hover:shadow-md transition
                        "
                    >

                        <MapPin
                            size={30}
                            className="text-blue-600 mb-3"
                        />

                        <h3 className="font-bold text-lg">

                            Indian Technology News

                        </h3>

                        <p className="
                            text-sm text-slate-500 mt-2 mb-4
                        ">

                            Indian IT companies, startups,
                            digital technology and innovation.

                        </p>

                        <span className="
                            flex items-center gap-2
                            text-blue-600 text-sm font-semibold
                        ">

                            Explore India News

                            <ArrowRight size={16} />

                        </span>

                    </Link>


                    <Link
                        to="/videos"
                        className="
                            bg-white border border-slate-200
                            rounded-xl p-5
                            hover:border-blue-500
                            hover:shadow-md transition
                        "
                    >

                        <Video
                            size={30}
                            className="text-red-600 mb-3"
                        />

                        <h3 className="font-bold text-lg">

                            Technology Videos

                        </h3>

                        <p className="
                            text-sm text-slate-500 mt-2 mb-4
                        ">

                            Technology announcements,
                            demonstrations and developer videos.

                        </p>

                        <span className="
                            flex items-center gap-2
                            text-blue-600 text-sm font-semibold
                        ">

                            Watch Videos

                            <ArrowRight size={16} />

                        </span>

                    </Link>

                </div>

            </section>


            {/* Section 5: Official Company Announcements */}

            <NewsFeed

                title="Official Company Announcements"

                fetchNews={getOfficialNews}

                query="days=7"

                limit={6}

            />


        </div>

    );

}
