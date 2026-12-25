
import { useEffect, useState } from 'react'
import VideoCard from '../components/VideoCard'
import api from '../services/api'

export default function Videos() {
  const [videos, setVideos] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    api.get('/api/videos/latest')
      .then(response => {
        setVideos(response.data.videos || [])
      })
      .catch(() => {
        setError('Video collection service is not available yet.')
      })
      .finally(() => {
        setLoading(false)
      })
  }, [])

  return (
    <main className="max-w-7xl mx-auto px-5 py-8">

      <h1 className="text-3xl font-bold mb-6">
        Technology News Videos
      </h1>

      {loading && <p>Loading videos...</p>}

      {error && (
        <p className="bg-amber-50 text-amber-800 p-4 rounded-lg">
          {error}
        </p>
      )}

      {!loading && !error && videos.length === 0 && (
        <p>No videos available yet.</p>
      )}

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">

        {videos.map(video => (
          <VideoCard
            key={video.video_id}
            video={video}
          />
        ))}

      </div>

    </main>
  )
}
