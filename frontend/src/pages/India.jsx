
import { useLocation } from 'react-router-dom'
import IndiaNavbar from '../components/IndiaNavbar'
import NewsFeed from '../components/NewsFeed'
import { searchNews } from '../services/api'

export default function India() {
  const location = useLocation()

  const params = new URLSearchParams(location.search)
  params.set('region', 'india')

  return (
    <>
      <IndiaNavbar />

      <NewsFeed
        title="Latest Indian Technology News"
        fetchNews={searchNews}
        query={params.toString()}
      />
    </>
  )
}
