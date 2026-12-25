
export default function VideoCard({ video }) {
  const validId = /^[A-Za-z0-9_-]{11}$/.test(video.video_id)

  return (
    <article className="bg-white border border-slate-200 rounded-xl overflow-hidden">

      {validId ? (
        <iframe
          className="w-full aspect-video"
          src={`https://www.youtube-nocookie.com/embed/${video.video_id}`}
          title={video.title}
          loading="lazy"
          allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen"
          allowFullScreen
        />
      ) : (
        <div className="aspect-video bg-slate-100 flex items-center justify-center">
          Video unavailable
        </div>
      )}

      <div className="p-4">

        <p className="text-blue-600 text-xs font-semibold">
          {video.category}
        </p>

        <h2 className="text-lg font-bold mt-2">
          {video.title}
        </h2>

        <p className="text-sm text-slate-500 mt-2">
          {video.source}
        </p>

      </div>

    </article>
  )
}
