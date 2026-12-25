
import { Link } from 'react-router-dom'

const categories = [
  { name: 'Latest India', query: '' },
  { name: 'ISRO', query: 'ISRO' },
  { name: 'Digital India', query: 'Digital India' },
  { name: 'Startups', query: 'startups' },
  { name: 'AI in India', query: 'artificial intelligence' },
  { name: 'IT Industry', query: 'IT industry' },
  { name: 'Research', query: 'research' },
  { name: 'Semiconductors', query: 'semiconductors' },
  { name: 'Government Initiatives', query: 'government' },
]

export default function IndiaNavbar() {
  return (
    <nav className="bg-orange-50 border-b border-orange-200">

      <div className="max-w-7xl mx-auto px-5 flex items-center gap-6 overflow-x-auto">

        <span className="font-bold text-orange-700 whitespace-nowrap">
          🇮🇳 INDIA
        </span>

        {categories.map((item) => (
          <Link
            key={item.name}
            to={
              item.query
                ? `/india?keyword=${encodeURIComponent(item.query)}`
                : '/india'
            }
            className="py-4 text-sm font-medium text-slate-700 whitespace-nowrap hover:text-orange-600"
          >
            {item.name}
          </Link>
        ))}

      </div>

    </nav>
  )
}
