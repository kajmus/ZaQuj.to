import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { getSessionId } from '../../lib/session'
import { verifySession, type AuthUser } from '../auth/auth-api'

interface TotalResponse {
  total: number
}

interface ProfileProgress {
  totalQuestions: number
  incorrectQuestions: number
  incorrectPercentage: number
}

const apiBaseUrl = (import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000/api').replace(/\/$/, '')

async function fetchTotal(path: string, sessionId: number): Promise<number> {
  const response = await fetch(`${apiBaseUrl}${path}`, {
    headers: { 'Session-Id': String(sessionId) },
  })
  if (!response.ok) throw new Error('Nie udało się pobrać statystyk nauki.')
  const data = await response.json() as TotalResponse
  return data.total
}

export default function ProfilePage() {
  const [user, setUser] = useState<AuthUser | null>(null)
  const [progress, setProgress] = useState<ProfileProgress | null>(null)
  const [loadError, setLoadError] = useState('')

  useEffect(() => {
    const sessionId = getSessionId()
    if (sessionId === null) return

    Promise.all([
      verifySession(sessionId),
      fetchTotal('/questions/', sessionId),
      fetchTotal('/flashcards/incorrect', sessionId),
    ]).then(([profile, totalQuestions, incorrectQuestions]) => {
      setUser(profile)
      setProgress({
        totalQuestions,
        incorrectQuestions,
        incorrectPercentage: totalQuestions === 0
          ? 0
          : Math.round((incorrectQuestions / totalQuestions) * 100),
      })
    }).catch((error: unknown) => {
      setLoadError(error instanceof Error ? error.message : 'Nie udało się pobrać profilu.')
    })
  }, [])

  return (
    <main className="min-h-screen bg-slate-50 px-5 py-8 text-slate-900 sm:px-8">
      <div className="mx-auto max-w-3xl">
        <Link to="/" className="text-sm font-medium text-indigo-700 hover:underline">← Strona główna</Link>
        <header className="mb-8 mt-6">
          <p className="text-sm font-semibold uppercase tracking-wide text-indigo-700">Konto</p>
          <h1 className="mt-2 text-3xl font-bold">Mój profil</h1>
          {user && <p className="mt-2 text-slate-600">Zalogowano jako {user.login}</p>}
        </header>

        {loadError && <p role="alert" className="mb-6 rounded-lg bg-rose-50 p-4 text-rose-800">{loadError}</p>}

        <section aria-labelledby="stats-heading" className="mb-10">
          <h2 id="stats-heading" className="mb-4 text-xl font-bold">Statystyki nauki</h2>
          {progress ? (
            <article className="rounded-2xl bg-indigo-700 p-6 text-white">
              <p className="text-sm font-semibold uppercase tracking-wide text-indigo-100">
                Pytania z ostatnią odpowiedzią oznaczoną jako błędna
              </p>
              <p className="mt-3 text-5xl font-bold">{progress.incorrectPercentage}%</p>
              <p className="mt-2 text-indigo-100">
                {progress.incorrectQuestions} z {progress.totalQuestions} pytań w całej bazie
              </p>
              <p className="mt-4 text-sm text-indigo-100">
                To odsetek całej bazy, a nie skuteczność odpowiedzi: pytania bez zapisanej odpowiedzi nie są liczone jako poprawne.
                Fiszki i quiz współdzielą ostatni zapisany wynik pytania.
              </p>
            </article>
          ) : !loadError ? (
            <p role="status" className="text-slate-600">Ładowanie statystyk…</p>
          ) : null}
          <article className="mt-4 rounded-xl border border-dashed border-slate-300 bg-slate-50 p-5">
            <h3 className="font-semibold">Egzaminy próbne</h3>
            <p className="mt-2 text-sm text-slate-600">Statystyki tego trybu pojawią się po jego integracji z profilem.</p>
          </article>
        </section>

        <section aria-labelledby="login-heading" className="rounded-2xl border border-slate-200 bg-white p-6">
          <h2 id="login-heading" className="text-xl font-bold">Dane logowania</h2>
          {user ? (
            <p className="mt-3 text-slate-700">Nazwa użytkownika: <span className="font-semibold">{user.login}</span></p>
          ) : !loadError ? (
            <p role="status" className="mt-3 text-slate-600">Ładowanie danych konta…</p>
          ) : null}
          <p className="mt-3 text-sm text-slate-500">
            Zmiana loginu lub hasła nie jest dostępna przez obecne API.
          </p>
        </section>
      </div>
    </main>
  )
}
