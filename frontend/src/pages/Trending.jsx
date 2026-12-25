
import NewsFeed from '../components/NewsFeed'
import { getTrendingNews } from '../services/api'

export default function Trending() {
  return (
    <NewsFeed
      title="Trending Technology News"
      fetchNews={getTrendingNews}
    />
  )
}
