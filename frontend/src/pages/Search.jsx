
import { useSearchParams } from 'react-router-dom'
import NewsFeed from '../components/NewsFeed'
import { searchNews } from '../services/api'

export default function Search() {
  const [params, setParams] = useSearchParams()

  return (
    <>
      <div className="max-w-7xl mx-auto px-5 pt-6">

        <input
          type="search"
          value={params.get('keyword') || ''}
          placeholder="Search technology news..."
          className="w-full bg-white border border-slate-300 rounded-lg p-4"
          onChange={event => {
            const next = new URLSearchParams(params)
            next.set('keyword', event.target.value)
            setParams(next, { replace: true })
          }}
        />

      </div>

      <NewsFeed
        title="Search Results"
        fetchNews={searchNews}
        query={params.toString()}
      />
    </>
  )
}
