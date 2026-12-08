import { Link } from 'react-router-dom'

interface RepeatButtonProps {
  to?: string
}

export default function RepeatButton({ to = '/quiz/incorrect' }: RepeatButtonProps) {
  return (
    <Link
      to={to}
      className="flex min-h-40 flex-col items-start justify-between gap-5 rounded-2xl border-2 border-indigo-700 bg-white p-6 text-left text-indigo-700 transition-colors hover:bg-indigo-50"
    >
      <div className="flex items-center gap-3">
        <span className="text-current [&_svg]:h-8 [&_svg]:w-8">
          <svg
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="1.8"
            strokeLinecap="round"
            strokeLinejoin="round"
            aria-hidden="true"
          >
            <path d="M3 12a9 9 0 0 1 15.4-6.4L21 8" />
            <path d="M21 3v5h-5M21 12a9 9 0 0 1-15.4 6.4L3 16" />
            <path d="M3 21v-5h5" />
          </svg>
        </span>
        <h2 className="text-xl font-bold">Powtórka</h2>
      </div>

      <p className="text-sm text-slate-600">
        Wróć do pytań, które wymagają jeszcze utrwalenia.
      </p>
    </Link>
  )
}