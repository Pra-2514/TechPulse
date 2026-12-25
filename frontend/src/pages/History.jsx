
import { useEffect, useState } from 'react'

import {
  History as HistoryIcon,
  Search,
  Globe,
  MapPin,
  CalendarDays,
  RefreshCw,
  Clock,
  ChevronLeft,
  ChevronRight,
  AlertCircle,
  Database,
} from 'lucide-react'

import {
  getHistoryEvents,
  getHistoryCategories,
  getHistoryYears,
} from '../services/api'


const regionOptions = [

  {
    label: 'All History',
    value: '',
    icon: HistoryIcon,
  },

  {
    label: 'World History',
    value: 'global',
    icon: Globe,
  },

  {
    label: 'Indian History',
    value: 'india',
    icon: MapPin,
  },

]


const categoryColors = {

  computers: 'bg-blue-100 text-blue-700',

  internet: 'bg-purple-100 text-purple-700',

  'artificial-intelligence':
    'bg-indigo-100 text-indigo-700',

  'space-technology':
    'bg-orange-100 text-orange-700',

  electronics:
    'bg-green-100 text-green-700',

  'digital-technology':
    'bg-cyan-100 text-cyan-700',

  gadgets:
    'bg-pink-100 text-pink-700',

}


function formatCategory(category = '') {

  return category
    .split('-')
    .map(word =>
      word.charAt(0).toUpperCase() + word.slice(1)
    )
    .join(' ')
}


export default function History() {

  // ========================================
  // State Management
  // ========================================

  const [events, setEvents] = useState([])

  const [categories, setCategories] = useState([])

  const [years, setYears] = useState([])

  const [decades, setDecades] = useState([])

  const [region, setRegion] = useState('')

  const [category, setCategory] = useState('')

  const [year, setYear] = useState('')

  const [decade, setDecade] = useState('')

  const [keyword, setKeyword] = useState('')

  const [searchQuery, setSearchQuery] = useState('')

  const [sort, setSort] = useState('asc')

  const [page, setPage] = useState(1)

  const [total, setTotal] = useState(0)

  const [totalPages, setTotalPages] = useState(0)

  const [loading, setLoading] = useState(true)

  const [error, setError] = useState('')

  const [filterError, setFilterError] = useState('')

  const [refresh, setRefresh] = useState(0)


  // ========================================
  // Load Categories, Years and Decades
  // ========================================

  useEffect(() => {

    const controller = new AbortController()

    async function loadFilters() {

      setFilterError('')

      try {

        const [categoryData, yearData] =
          await Promise.all([

            getHistoryCategories(controller.signal),

            getHistoryYears(controller.signal),

          ])

        if (!controller.signal.aborted) {

          setCategories(
            categoryData.categories || []
          )

          setYears(
            yearData.years || []
          )

          setDecades(
            yearData.decades || []
          )

        }

      } catch {

        if (!controller.signal.aborted) {

          setFilterError(
            'Unable to load available history filters.'
          )

        }

      }

    }

    loadFilters()

    return () => controller.abort()

  }, [refresh])


  // ========================================
  // Fetch Historical Events
  // ========================================

  useEffect(() => {

    const controller = new AbortController()

    async function loadHistory() {

      setLoading(true)

      setError('')

      try {

        const data = await getHistoryEvents({

          region: region || undefined,

          category: category || undefined,

          year: year || undefined,

          decade: decade || undefined,

          keyword: searchQuery || undefined,

          sort,

          page,

          limit: 10,

        }, controller.signal)


        if (!controller.signal.aborted) {

          setEvents(data.events || [])

          setTotal(data.total || 0)

          setTotalPages(data.total_pages || 0)

        }

      } catch {

        if (!controller.signal.aborted) {

          setError(
            'Unable to connect to the technology history database.'
          )

        }

      } finally {

        if (!controller.signal.aborted) {

          setLoading(false)

        }

      }

    }

    loadHistory()

    return () => controller.abort()

  }, [

    region,
    category,
    year,
    decade,
    searchQuery,
    sort,
    page,
    refresh,

  ])


  // ========================================
  // Search Handler
  // ========================================

  function handleSearch(event) {

    event.preventDefault()

    setPage(1)

    setSearchQuery(keyword.trim())

  }


  // ========================================
  // Reset Filters
  // ========================================

  function resetFilters() {

    setRegion('')

    setCategory('')

    setYear('')

    setDecade('')

    setKeyword('')

    setSearchQuery('')

    setSort('asc')

    setPage(1)

  }


  // ========================================
  // Frontend UI
  // ========================================

  return (

    <section className="max-w-7xl mx-auto px-4 md:px-6 py-6">


      {/* Page Heading */}

      <div className="flex flex-wrap items-center justify-between gap-4 mb-6">

        <div>

          <h1 className="flex items-center gap-3 text-2xl md:text-3xl font-bold text-slate-900">

            <HistoryIcon
              size={30}
              className="text-blue-600"
            />

            Technology History

          </h1>

          <p className="text-slate-500 mt-2">

            Explore historical technology developments
            across the world and India.

          </p>

        </div>


        <button

          onClick={() =>
            setRefresh(value => value + 1)
          }

          disabled={loading}

          className="flex items-center gap-2 border border-slate-200 bg-white px-4 py-2 rounded-lg text-blue-600 hover:bg-blue-50 disabled:opacity-50"

        >

          <RefreshCw

            size={17}

            className={
              loading ? 'animate-spin' : ''
            }

          />

          Refresh

        </button>

      </div>


      {/* Region Navigation */}

      <div className="flex flex-wrap gap-3 border-b border-slate-200 pb-4 mb-6">

        {regionOptions.map(item => {

          const Icon = item.icon

          return (

            <button

              key={item.label}

              onClick={() => {

                setRegion(item.value)

                setPage(1)

              }}

              className={`flex items-center gap-2 px-5 py-3 rounded-lg font-medium transition ${
                region === item.value
                  ? 'bg-blue-600 text-white'
                  : 'bg-white border border-slate-200 text-slate-700 hover:bg-slate-100'
              }`}

            >

              <Icon size={18} />

              {item.label}

            </button>

          )

        })}

      </div>


      {/* Search and Filters */}

      <div className="bg-white border border-slate-200 rounded-xl p-5 mb-6">


        {/* Search Bar */}

        <form

          onSubmit={handleSearch}

          className="flex flex-wrap gap-3 mb-5"

        >

          <div className="flex flex-1 min-w-48 items-center border border-slate-300 rounded-lg px-3">

            <Search

              size={20}

              className="text-slate-400"

            />

            <input

              type="search"

              value={keyword}

              onChange={event =>
                setKeyword(event.target.value)
              }

              placeholder="Search historical technology events..."

              maxLength={100}

              className="w-full px-3 py-3 outline-none"

            />

          </div>


          <button

            type="submit"

            className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg"

          >

            Search

          </button>

        </form>


        {/* Category and Date Filters */}

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">


          <div>

            <label
              htmlFor="history-category"
              className="block text-sm font-medium mb-2"
            >

              Category

            </label>

            <select

              id="history-category"

              value={category}

              onChange={event => {

                setCategory(event.target.value)

                setPage(1)

              }}

              className="w-full border border-slate-300 rounded-lg p-3"

            >

              <option value="">
                All Categories
              </option>

              {categories.map(item => (

                <option
                  key={item}
                  value={item}
                >

                  {formatCategory(item)}

                </option>

              ))}

            </select>

          </div>


          <div>

            <label
              htmlFor="history-year"
              className="block text-sm font-medium mb-2"
            >

              Year

            </label>

            <select

              id="history-year"

              value={year}

              onChange={event => {

                setYear(event.target.value)

                setDecade('')

                setPage(1)

              }}

              className="w-full border border-slate-300 rounded-lg p-3"

            >

              <option value="">
                All Years
              </option>

              {years.map(item => (

                <option
                  key={item}
                  value={item}
                >

                  {item}

                </option>

              ))}

            </select>

          </div>


          <div>

            <label
              htmlFor="history-decade"
              className="block text-sm font-medium mb-2"
            >

              Decade

            </label>

            <select

              id="history-decade"

              value={decade}

              onChange={event => {

                setDecade(event.target.value)

                setYear('')

                setPage(1)

              }}

              className="w-full border border-slate-300 rounded-lg p-3"

            >

              <option value="">
                All Decades
              </option>

              {decades.map(item => (

                <option
                  key={item}
                  value={item}
                >

                  {item}s

                </option>

              ))}

            </select>

          </div>


          <div>

            <label
              htmlFor="history-sort"
              className="block text-sm font-medium mb-2"
            >

              Sort By

            </label>

            <select

              id="history-sort"

              value={sort}

              onChange={event => {

                setSort(event.target.value)

                setPage(1)

              }}

              className="w-full border border-slate-300 rounded-lg p-3"

            >

              <option value="asc">
                Oldest First
              </option>

              <option value="desc">
                Newest First
              </option>

            </select>

          </div>

        </div>


        <button

          onClick={resetFilters}

          className="mt-4 text-sm font-medium text-blue-600 hover:underline"

        >

          Reset All Filters

        </button>


        {filterError && (

          <p className="mt-3 text-sm text-amber-700">

            {filterError}

          </p>

        )}

      </div>


      {/* Results Information */}

      {!loading && !error && (

        <div className="flex items-center gap-2 text-slate-600 mb-6">

          <Database size={18} />

          <span>

            {total} historical events found

          </span>

        </div>

      )}


      {/* Loading State */}

      {loading && (

        <div className="flex flex-col items-center py-16">

          <RefreshCw

            size={32}

            className="animate-spin text-blue-600"

          />

          <p className="mt-4 text-slate-500">

            Loading technology history...

          </p>

        </div>

      )}


      {/* Error State */}

      {error && (

        <div className="bg-red-50 border border-red-200 rounded-xl p-6 text-red-700">

          <div className="flex items-center gap-2">

            <AlertCircle size={22} />

            <h2 className="font-bold">

              Database Connection Error

            </h2>

          </div>

          <p className="mt-3">

            {error}

          </p>

          <button

            onClick={() =>
              setRefresh(value => value + 1)
            }

            className="mt-4 bg-red-600 text-white px-4 py-2 rounded-lg"

          >

            Try Again

          </button>

        </div>

      )}


      {/* Empty State */}

      {!loading && !error && events.length === 0 && (

        <div className="text-center py-16">

          <Clock

            size={45}

            className="mx-auto text-slate-400"

          />

          <h2 className="text-xl font-bold mt-4">

            No Historical Events Found

          </h2>

          <p className="text-slate-500 mt-2">

            Try changing your search or filters.
            If the database is empty, initialize
            the historical dataset first.

          </p>

          <button

            onClick={resetFilters}

            className="mt-5 bg-blue-600 text-white px-5 py-2 rounded-lg"

          >

            Reset Filters

          </button>

        </div>

      )}


      {/* Historical Timeline */}

      {!loading && !error && events.length > 0 && (

        <div className="relative border-l-2 border-blue-200 ml-3 md:ml-6 pl-6 md:pl-8">

          {events.map(event => (

            <article

              key={`${event.year}-${event.title}`}

              className="relative bg-white border border-slate-200 rounded-xl p-5 mb-6 hover:shadow-md transition"

            >

              {/* Timeline Point */}

              <div className="absolute -left-[33px] md:-left-[41px] top-7 w-4 h-4 rounded-full bg-blue-600 border-4 border-white" />


              {/* Year and Region */}

              <div className="flex flex-wrap items-center justify-between gap-3">

                <div className="flex items-center gap-2 text-blue-600 font-bold text-xl">

                  <CalendarDays size={21} />

                  {event.year}

                </div>


                <span className="flex items-center gap-2 bg-slate-100 text-slate-700 text-xs font-semibold px-3 py-1 rounded-full">

                  {event.region === 'india' ? (

                    <MapPin size={14} />

                  ) : (

                    <Globe size={14} />

                  )}

                  {event.region === 'india'
                    ? 'India'
                    : 'World'}

                </span>

              </div>


              {/* Event Title */}

              <h2 className="text-xl font-bold text-slate-900 mt-4">

                {event.title}

              </h2>


              {/* Event Description */}

              <p className="text-slate-600 leading-relaxed mt-3">

                {event.description}

              </p>


              {/* Event Category */}

              <span

                className={`inline-block mt-4 px-3 py-1 rounded-full text-xs font-semibold ${
                  categoryColors[event.category] ||
                  'bg-slate-100 text-slate-700'
                }`}

              >

                {formatCategory(event.category)}

              </span>

            </article>

          ))}

        </div>

      )}


      {/* Pagination */}

      {!loading && !error && totalPages > 1 && (

        <div className="flex items-center justify-center gap-4 mt-8">

          <button

            disabled={page === 1}

            onClick={() =>
              setPage(value => value - 1)
            }

            className="flex items-center gap-2 border border-slate-300 rounded-lg px-4 py-2 disabled:opacity-40"

          >

            <ChevronLeft size={18} />

            Previous

          </button>


          <span className="text-sm font-medium">

            Page {page} of {totalPages}

          </span>


          <button

            disabled={page >= totalPages}

            onClick={() =>
              setPage(value => value + 1)
            }

            className="flex items-center gap-2 bg-blue-600 text-white rounded-lg px-4 py-2 disabled:opacity-40"

          >

            Next

            <ChevronRight size={18} />

          </button>

        </div>

      )}

    </section>

  )

}
