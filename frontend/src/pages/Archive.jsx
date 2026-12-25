
import { useEffect, useState } from 'react'

import {
    Archive as ArchiveIcon,
    Globe,
    MapPin,
    Search,
    CalendarDays,
    Newspaper,
    ExternalLink,
    RefreshCw,
    ChevronLeft,
    ChevronRight
} from 'lucide-react'

import {
    getArchivedNews,
    getArchiveYears,
    getArchiveStats
} from '../services/api'


const initialFilters = {
    region: '',
    keyword: '',
    year: '',
    month: '',
    category: '',
    start_date: '',
    end_date: '',
    sort: 'latest'
}

const months = [
    'January', 'February', 'March',
    'April', 'May', 'June',
    'July', 'August', 'September',
    'October', 'November', 'December'
]

const categories = [
    'technology',
    'artificial-intelligence',
    'cybersecurity',
    'startups',
    'cloud-computing',
    'software',
    'gadgets',
    'semiconductors',
    'space-technology',
    'robotics'
]


function formatDate(value) {
    if (!value) return 'Date unavailable'

    return new Date(value).toLocaleDateString(
        'en-IN',
        {
            day: 'numeric',
            month: 'long',
            year: 'numeric',
            timeZone: 'UTC'
        }
    )
}


function formatCategory(value) {
    return (value || 'technology')
        .split('-')
        .map(word =>
            word.charAt(0).toUpperCase() + word.slice(1)
        )
        .join(' ')
}


// ==========================================
// Archive Page
// ==========================================

export default function Archive() {

    const [articles, setArticles] = useState([])
    const [years, setYears] = useState([])
    const [stats, setStats] = useState({})

    const [filters, setFilters] = useState(initialFilters)
    const [appliedFilters, setAppliedFilters] =
        useState(initialFilters)

    const [loading, setLoading] = useState(true)
    const [error, setError] = useState('')
    const [filterError, setFilterError] = useState('')

    const [page, setPage] = useState(1)
    const [total, setTotal] = useState(0)
    const [totalPages, setTotalPages] = useState(0)
    const [refresh, setRefresh] = useState(0)


    // Load archive statistics and years

    useEffect(() => {

        const controller = new AbortController()

        Promise.all([
            getArchiveYears(controller.signal),
            getArchiveStats(controller.signal)
        ])
            .then(([yearData, statsData]) => {

                if (controller.signal.aborted) return

                setYears(yearData.years || [])
                setStats(statsData || {})
                setFilterError('')

            })
            .catch(() => {

                if (!controller.signal.aborted) {
                    setFilterError(
                        'Archive statistics are currently unavailable.'
                    )
                }

            })

        return () => controller.abort()

    }, [refresh])


    // Load archived articles

    useEffect(() => {

        const controller = new AbortController()

        async function loadArchive() {

            setLoading(true)
            setError('')

            try {

                const params = Object.fromEntries(
                    Object.entries(appliedFilters)
                        .filter(([, value]) => value !== '')
                )

                const data = await getArchivedNews(
                    {
                        ...params,
                        page,
                        limit: 15
                    },
                    controller.signal
                )

                if (controller.signal.aborted) return

                setArticles(data.articles || [])
                setTotal(data.total || 0)
                setTotalPages(data.total_pages || 0)

            } catch {

                if (!controller.signal.aborted) {

                    setError(
                        'Unable to load archived news. Check your FastAPI backend.'
                    )

                    setArticles([])
                }

            } finally {

                if (!controller.signal.aborted) {
                    setLoading(false)
                }

            }
        }

        loadArchive()

        return () => controller.abort()

    }, [appliedFilters, page, refresh])


    function updateFilter(name, value) {

        setFilters(previous => ({
            ...previous,
            [name]: value,
            ...(name === 'year' && !value
                ? { month: '' }
                : {})
        }))

    }


    function selectRegion(region) {

        setFilters(previous => ({
            ...previous,
            region
        }))

        setAppliedFilters(previous => ({
            ...previous,
            region
        }))

        setPage(1)

    }


    function applyFilters(event) {

        event.preventDefault()

        if (
            filters.start_date &&
            filters.end_date &&
            filters.start_date > filters.end_date
        ) {
            setError('Start date must be before end date.')
            return
        }

        setError('')

        setAppliedFilters({
            ...filters,
            keyword: filters.keyword.trim()
        })

        setPage(1)

    }


    function resetFilters() {

        setFilters({ ...initialFilters })
        setAppliedFilters({ ...initialFilters })
        setError('')
        setPage(1)

    }


    const inputClass =
        'w-full border border-slate-300 rounded-lg px-3 py-2 bg-white text-slate-800'


    return (

        <div className="max-w-7xl mx-auto px-4 py-8">

            {/* Page Heading */}

            <div className="flex flex-wrap items-center justify-between gap-4 mb-8">

                <div>

                    <h1 className="text-3xl font-bold flex items-center gap-3">

                        <ArchiveIcon
                            className="text-blue-600"
                            size={32}
                        />

                        Technology News Archive

                    </h1>

                    <p className="text-slate-500 mt-2">
                        Explore previously collected global and Indian technology news.
                    </p>

                </div>

                <button
                    onClick={() => setRefresh(value => value + 1)}
                    className="flex items-center gap-2 bg-blue-600 text-white px-4 py-2 rounded-lg"
                >

                    <RefreshCw size={17} />

                    Refresh

                </button>

            </div>


            {/* Archive Statistics */}

            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">

                {[
                    {
                        label: 'Total Archived News',
                        value: stats.total_archived_articles,
                        icon: ArchiveIcon
                    },
                    {
                        label: 'World News',
                        value: stats.global_articles,
                        icon: Globe
                    },
                    {
                        label: 'Indian News',
                        value: stats.india_articles,
                        icon: MapPin
                    }
                ].map(item => (

                    <div
                        key={item.label}
                        className="bg-white border border-slate-200 rounded-xl p-5"
                    >

                        <item.icon
                            size={25}
                            className="text-blue-600 mb-3"
                        />

                        <p className="text-slate-500 text-sm">
                            {item.label}
                        </p>

                        <h2 className="text-3xl font-bold mt-2">
                            {item.value ?? '—'}
                        </h2>

                    </div>

                ))}

            </div>

            {filterError && (
                <p className="text-amber-700 mb-4">
                    {filterError}
                </p>
            )}


            {/* Region Navigation */}

            <div className="flex flex-wrap gap-3 mb-6">

                {[
                    { label: 'All News', value: '' },
                    { label: 'World Archive', value: 'global' },
                    { label: 'India Archive', value: 'india' }
                ].map(item => (

                    <button
                        key={item.label}
                        onClick={() => selectRegion(item.value)}
                        className={`px-5 py-2 rounded-lg font-medium ${
                            filters.region === item.value
                                ? 'bg-blue-600 text-white'
                                : 'bg-white border text-slate-700'
                        }`}
                    >

                        {item.label}

                    </button>

                ))}

            </div>


            {/* Archive Filters */}

            <form
                onSubmit={applyFilters}
                className="bg-white border border-slate-200 rounded-xl p-5 mb-8"
            >

                <h2 className="font-bold text-lg mb-4 flex items-center gap-2">

                    <Search size={20} />

                    Search Historical News

                </h2>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">

                    <div>

                        <label className="block text-sm mb-2">
                            Keyword
                        </label>

                        <input
                            type="text"
                            placeholder="Search technology news..."
                            value={filters.keyword}
                            onChange={e =>
                                updateFilter('keyword', e.target.value)
                            }
                            className={inputClass}
                        />

                    </div>

                    <div>

                        <label className="block text-sm mb-2">
                            Year
                        </label>

                        <select
                            value={filters.year}
                            onChange={e =>
                                updateFilter('year', e.target.value)
                            }
                            className={inputClass}
                        >

                            <option value="">All Years</option>

                            {years.map(item => (

                                <option
                                    key={item.year}
                                    value={item.year}
                                >

                                    {item.year} ({item.total})

                                </option>

                            ))}

                        </select>

                    </div>

                    <div>

                        <label className="block text-sm mb-2">
                            Month
                        </label>

                        <select
                            value={filters.month}
                            disabled={!filters.year}
                            onChange={e =>
                                updateFilter('month', e.target.value)
                            }
                            className={inputClass}
                        >

                            <option value="">All Months</option>

                            {months.map((month, index) => (

                                <option
                                    key={month}
                                    value={index + 1}
                                >

                                    {month}

                                </option>

                            ))}

                        </select>

                    </div>

                    <div>

                        <label className="block text-sm mb-2">
                            Category
                        </label>

                        <select
                            value={filters.category}
                            onChange={e =>
                                updateFilter('category', e.target.value)
                            }
                            className={inputClass}
                        >

                            <option value="">All Categories</option>

                            {categories.map(category => (

                                <option
                                    key={category}
                                    value={category}
                                >

                                    {formatCategory(category)}

                                </option>

                            ))}

                        </select>

                    </div>

                    <div>

                        <label className="block text-sm mb-2">
                            Start Date
                        </label>

                        <input
                            type="date"
                            value={filters.start_date}
                            onChange={e =>
                                updateFilter('start_date', e.target.value)
                            }
                            className={inputClass}
                        />

                    </div>

                    <div>

                        <label className="block text-sm mb-2">
                            End Date
                        </label>

                        <input
                            type="date"
                            value={filters.end_date}
                            onChange={e =>
                                updateFilter('end_date', e.target.value)
                            }
                            className={inputClass}
                        />

                    </div>

                    <div>

                        <label className="block text-sm mb-2">
                            Sort By
                        </label>

                        <select
                            value={filters.sort}
                            onChange={e =>
                                updateFilter('sort', e.target.value)
                            }
                            className={inputClass}
                        >

                            <option value="latest">
                                Latest First
                            </option>

                            <option value="oldest">
                                Oldest First
                            </option>

                        </select>

                    </div>

                </div>

                <div className="flex gap-3 mt-5">

                    <button
                        type="submit"
                        className="bg-blue-600 text-white px-5 py-2 rounded-lg"
                    >

                        Apply Filters

                    </button>

                    <button
                        type="button"
                        onClick={resetFilters}
                        className="border px-5 py-2 rounded-lg"
                    >

                        Reset

                    </button>

                </div>

            </form>


            {/* Archive Results */}

            <h2 className="text-xl font-bold mb-5">

                Archived Articles ({total})

            </h2>

            {loading && (

                <div className="text-center py-16 text-slate-500">
                    Loading archived news...
                </div>

            )}

            {error && (

                <div className="bg-red-50 text-red-700 p-5 rounded-lg mb-4">
                    {error}
                </div>

            )}

            {!loading && !error && articles.length === 0 && (

                <div className="bg-white border rounded-xl text-center py-16">

                    <Newspaper
                        size={45}
                        className="mx-auto text-slate-400 mb-4"
                    />

                    <h3 className="text-lg font-semibold">
                        No archived articles found
                    </h3>

                    <p className="text-slate-500 mt-2">
                        Try changing your filters or collect more news.
                    </p>

                </div>

            )}

            {!loading && !error && (

                <div className="space-y-4">

                    {articles.map(article => (

                        <article
                            key={article.url}
                            className="bg-white border border-slate-200 rounded-xl overflow-hidden flex flex-col md:flex-row"
                        >

                            {article.image_url ? (

                                <img
                                    src={article.image_url}
                                    alt={article.title}
                                    loading="lazy"
                                    className="w-full md:w-56 h-48 object-cover"
                                />

                            ) : (

                                <div className="w-full md:w-56 h-48 bg-slate-100 flex items-center justify-center">

                                    <Newspaper
                                        size={40}
                                        className="text-slate-400"
                                    />

                                </div>

                            )}

                            <div className="p-5 flex-1">

                                <div className="flex flex-wrap gap-2 mb-3">

                                    <span className="bg-blue-50 text-blue-700 px-3 py-1 rounded text-xs">

                                        {formatCategory(article.category)}

                                    </span>

                                    <span className="bg-slate-100 px-3 py-1 rounded text-xs">

                                        {article.region === 'india'
                                            ? 'India'
                                            : 'World'}

                                    </span>

                                </div>

                                <h3 className="text-xl font-bold mb-2">

                                    {article.title}

                                </h3>

                                <p className="text-slate-600 line-clamp-3">

                                    {article.description}

                                </p>

                                <div className="flex flex-wrap items-center gap-4 text-sm text-slate-500 mt-4">

                                    <span>{article.source}</span>

                                    <span className="flex items-center gap-1">

                                        <CalendarDays size={15} />

                                        {formatDate(article.published_at)}

                                    </span>

                                </div>

                                {/^https?:\/\//i.test(article.url || '') && (

                                    <a
                                        href={article.url}
                                        target="_blank"
                                        rel="noopener noreferrer"
                                        className="inline-flex items-center gap-2 text-blue-600 font-medium mt-4"
                                    >

                                        Read Original Article

                                        <ExternalLink size={15} />

                                    </a>

                                )}

                            </div>

                        </article>

                    ))}

                </div>

            )}


            {/* Pagination */}

            {!loading && !error && totalPages > 1 && (

                <div className="flex justify-center items-center gap-4 mt-8">

                    <button
                        disabled={page <= 1}
                        onClick={() => setPage(value => value - 1)}
                        className="border rounded-lg p-2 disabled:opacity-40"
                    >

                        <ChevronLeft />

                    </button>

                    <span>

                        Page {page} of {totalPages}

                    </span>

                    <button
                        disabled={page >= totalPages}
                        onClick={() => setPage(value => value + 1)}
                        className="border rounded-lg p-2 disabled:opacity-40"
                    >

                        <ChevronRight />

                    </button>

                </div>

            )}

        </div>

    )
}
