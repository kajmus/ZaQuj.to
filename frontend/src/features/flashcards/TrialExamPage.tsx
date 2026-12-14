import { useEffect, useMemo, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import Flashcard, { type FlashcardData } from './Flashcard'
import { fetchFlashcards } from './flashcards-api'
import { saveQuestionProgress } from '../../lib/question-progress'
import {
  createTrialExam,
  fetchFailedTrialExamCards,
  finishTrialExam,
  saveTrialExamAnswer,
} from './trial-exam-api'

type Rating = 'incorrect' | 'correct'

function shuffle<T>(items: T[]): T[] {
  const shuffled = [...items]
  for (let index = shuffled.length - 1; index > 0; index -= 1) {
    const randomIndex = Math.floor(Math.random() * (index + 1))
    ;[shuffled[index], shuffled[randomIndex]] = [shuffled[randomIndex], shuffled[index]]
  }
  return shuffled
}

interface TrialExamPageProps {
  cards?: FlashcardData[]
}

export default function TrialExamPage({ cards }: TrialExamPageProps) {
  const { attemptId: repeatAttemptParam } = useParams()
  const [loadedCards, setLoadedCards] = useState<FlashcardData[]>([])
  const [loadState, setLoadState] = useState<'loading' | 'error' | 'success'>(
    cards === undefined ? 'loading' : 'success',
  )
  const [retryCount, setRetryCount] = useState(0)
  const [currentIndex, setCurrentIndex] = useState(0)
  const [ratings, setRatings] = useState<Record<string, Rating>>({})
  const [isComplete, setIsComplete] = useState(false)
  const [attemptId, setAttemptId] = useState<number | null>(null)
  const [progressSaveError, setProgressSaveError] = useState(false)

  const examCards = useMemo(() => shuffle(cards ?? loadedCards).slice(0, 3), [cards, loadedCards])
  const currentCard = examCards[currentIndex]
  const correctCount = Object.values(ratings).filter((rating) => rating === 'correct').length
  const incorrectCount = Object.values(ratings).filter((rating) => rating === 'incorrect').length

  useEffect(() => {
    if (cards !== undefined) return

    const controller = new AbortController()
    const repeatAttemptId = repeatAttemptParam === undefined ? undefined : Number(repeatAttemptParam)
    const loadCards = repeatAttemptId === undefined
      ? fetchFlashcards(undefined, controller.signal)
      : fetchFailedTrialExamCards(repeatAttemptId)

    loadCards
      .then(async (result) => {
        if (result.length > 0) setAttemptId(await createTrialExam())
        setLoadedCards(result)
        setLoadState('success')
      })
      .catch(() => {
        if (!controller.signal.aborted) setLoadState('error')
      })

    return () => controller.abort()
  }, [cards, retryCount, repeatAttemptParam])

  async function rateCurrentCard(rating: Rating) {
    if (!currentCard) return

    setProgressSaveError(false)
    setRatings((currentRatings) => ({ ...currentRatings, [currentCard.id]: rating }))
    const saves: Promise<unknown>[] = [saveQuestionProgress(currentCard.id, rating === 'correct')]
    if (attemptId !== null) {
      saves.push(saveTrialExamAnswer(attemptId, currentCard.id, rating === 'correct'))
    }
    if (currentIndex === examCards.length - 1) {
      const results = await Promise.allSettled(saves)
      if (results.some((result) => result.status === 'rejected')) setProgressSaveError(true)
      if (attemptId !== null) {
        try {
          await finishTrialExam(attemptId)
        } catch {
          setProgressSaveError(true)
        }
      }
      setIsComplete(true)
    } else {
      void Promise.allSettled(saves).then((results) => {
        if (results.some((result) => result.status === 'rejected')) setProgressSaveError(true)
      })
      setCurrentIndex((index) => index + 1)
    }
  }

  const isLoading = cards === undefined && loadState === 'loading'
  const loadError = cards === undefined && loadState === 'error'

  return (
    <main className="min-h-screen bg-slate-50 px-5 py-8 text-slate-900 sm:px-8">
      <div className="mx-auto max-w-2xl">
        {!isComplete && (
          <Link to="/" className="text-sm font-medium text-indigo-700 underline-offset-4 hover:underline">
            Strona główna
          </Link>
        )}

        <header className="mb-8 mt-10">
          <p className="text-sm font-semibold uppercase tracking-wide text-indigo-700">Egzamin próbny</p>
          <h1 className="mt-2 text-3xl font-bold">Egzamin próbny z fiszek</h1>
        </header>

        {isLoading ? (
          <p role="status" className="rounded-xl border border-slate-200 bg-white p-8 text-slate-600">
            Ładowanie fiszek...
          </p>
        ) : loadError ? (
          <section role="alert" className="rounded-xl border border-rose-200 bg-rose-50 p-8 text-rose-800">
            <p>Nie udało się pobrać fiszek.</p>
            <button
              type="button"
              onClick={() => {
                setLoadState('loading')
                setRetryCount((count) => count + 1)
              }}
              className="mt-4 rounded-lg border border-rose-300 px-4 py-2 font-medium hover:bg-rose-100"
            >
              Spróbuj ponownie
            </button>
          </section>
        ) : isComplete ? (
          <section className="flex flex-col items-center">
            {progressSaveError && (
              <p role="alert" className="mb-4 rounded-lg border border-rose-200 bg-rose-50 p-4 text-rose-800">
                Nie udało się zapisać pełnego wyniku egzaminu.
              </p>
            )}
            <Link
              to="/"
              className="inline-flex min-h-20 w-full max-w-md items-center justify-center rounded-lg bg-indigo-700 px-6 py-4 text-center text-lg font-semibold text-white transition-colors hover:bg-indigo-800"
            >
              Powrót do strony głównej
            </Link>
            <div className="mt-6 grid w-full grid-cols-2 gap-3 text-center" aria-live="polite">
              <p className="rounded-lg border border-rose-200 bg-rose-50 px-3 py-2 text-sm font-medium text-rose-800">
                Niepoprawne: {incorrectCount}
              </p>
              <p className="rounded-lg border border-emerald-200 bg-emerald-50 px-3 py-2 text-sm font-medium text-emerald-800">
                Poprawne: {correctCount}
              </p>
            </div>
            {incorrectCount > 0 && attemptId !== null && (
              <Link
                to={`/trial-exam/repeat/${attemptId}`}
                className="mt-4 inline-flex min-h-12 w-full max-w-md items-center justify-center rounded-lg border border-indigo-700 bg-white px-5 py-3 text-center font-semibold text-indigo-700 hover:bg-indigo-50"
              >
                Powtórz błędne karty
              </Link>
            )}
          </section>
        ) : currentCard ? (
          <>
            <p className="mb-3 text-right text-sm font-medium text-slate-600" aria-live="polite">
              Karta {currentIndex + 1} z {examCards.length}
            </p>
            <Flashcard
              key={currentCard.id}
              frontText={currentCard.frontText}
              backText={currentCard.backText}
              onRate={rateCurrentCard}
            />
            <div className="mt-4 grid grid-cols-2 gap-3 text-center" aria-live="polite">
              <p className="rounded-lg border border-rose-200 bg-rose-50 px-3 py-2 text-sm font-medium text-rose-800">
                Niepoprawne: {incorrectCount}
              </p>
              <p className="rounded-lg border border-emerald-200 bg-emerald-50 px-3 py-2 text-sm font-medium text-emerald-800">
                Poprawne: {correctCount}
              </p>
            </div>
          </>
        ) : (
          <p className="rounded-xl border border-slate-200 bg-white p-8 text-slate-600">
            Egzamin wymaga co najmniej jednej fiszki.
          </p>
        )}
      </div>
    </main>
  )
}
