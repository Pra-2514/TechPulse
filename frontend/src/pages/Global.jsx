
import NewsFeed from '../components/NewsFeed'
import { getGlobalNews } from '../services/api'

export default function Global() {
  return (
    <NewsFeed
      title="World Technology News"
      fetchNews={getGlobalNews}
    />
  )
}
