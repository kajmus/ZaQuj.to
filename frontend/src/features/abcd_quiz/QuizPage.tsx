import { useEffect, useMemo, useState } from 'react'
import { Link, useLocation, useParams } from 'react-router-dom'
import QuizCard from './QuizCard'
import {
  fetchCategoryQuizQuestions,
  fetchIncorrectCategoryQuizQuestions,
  fetchIncorrectQuizQuestions,
  fetchIncorrectTopicQuizQuestions,
  fetchQuizQuestions,
  type QuizQuestion,
} from './quiz-api'
import { saveQuestionProgress } from '../../lib/question-progress'

interface QuizPageProps {
  questions?: QuizQuestion[]
  mode?: 'quiz' | 'trial-exam'
}

function shuffle<T>(items: T[]): T[] {
  const shuffled = [...items]
  for (let index = shuffled.length - 1; index > 0; index -= 1) {
    const randomIndex = Math.floor(Math.random() * (index + 1))
    ;[shuffled[index], shuffled[randomIndex]] = [shuffled[randomIndex], shuffled[index]]
  }
  return shuffled
}

export default function QuizPage({ questions, mode = 'quiz' }: QuizPageProps) {
  const { topicId: routeTopicId, categoryId: routeCategoryId } = useParams()
  const location = useLocation()
  const isIncorrectQuiz = location.pathname.startsWith('/quiz/incorrect')
  const topicId = routeTopicId === undefined ? undefined : Number(routeTopicId)
  const categoryId = routeCategoryId === undefined ? undefined : Number(routeCategoryId)
  const [loadedQuestions, setLoadedQuestions] = useState<QuizQuestion[]>([])
  const [loadState, setLoadState] = useState<'loading' | 'error' | 'success'>(
    questions === undefined ? 'loading' : 'success',
  )
  const [retryCount, setRetryCount] = useState(0)
  const [currentIndex, setCurrentIndex] = useState(0)
  const [selectedAnswer, setSelectedAnswer] = useState<string | null>(null)
  const [correctCount, setCorrectCount] = useState(0)
  const [incorrectCount, setIncorrectCount] = useState(0)
  const [isComplete, setIsComplete] = useState(false)
  const [progressSaveError, setProgressSaveError] = useState(false)

  const activeQuestions = useMemo(
    () => {
      const randomized = shuffle(questions ?? loadedQuestions)
      return mode === 'trial-exam' ? randomized.slice(0, 3) : randomized
    },
    [questions, loadedQuestions, mode],
  )
  const currentQuestion = activeQuestions[currentIndex]
  const answers = useMemo(() => {
    if (!currentQuestion) return []
    return shuffle([currentQuestion.correctAnswer, ...currentQuestion.wrongAnswers])
  }, [currentQuestion])

  useEffect(() => {
    if (questions !== undefined) return
    const controller = new AbortController()

    const loadQuestions = isIncorrectQuiz
      ? categoryId !== undefined
        ? fetchIncorrectCategoryQuizQuestions(categoryId, controller.signal)
        : topicId !== undefined
          ? fetchIncorrectTopicQuizQuestions(topicId, controller.signal)
          : fetchIncorrectQuizQuestions(controller.signal)
      : categoryId !== undefined
        ? fetchCategoryQuizQuestions(categoryId, controller.signal)
        : fetchQuizQuestions(topicId, controller.signal)

    loadQuestions
      .then((result) => {
        setLoadedQuestions(result)
        setLoadState('success')
      })
      .catch(() => {
        if (!controller.signal.aborted) setLoadState('error')
      })

    return () => controller.abort()
  }, [questions, retryCount, topicId, categoryId, isIncorrectQuiz])

  function selectAnswer(answer: string) {
    if (!currentQuestion || selectedAnswer !== null) return

    const isCorrect = answer === currentQuestion.correctAnswer
    setSelectedAnswer(answer)
    setProgressSaveError(false)
    if (isCorrect) {
      setCorrectCount((count) => count + 1)
    } else {
      setIncorrectCount((count) => count + 1)
    }

    void saveQuestionProgress(currentQuestion.id, isCorrect)
      .catch(() => setProgressSaveError(true))
  }

  function showNextQuestion() {
    if (currentIndex === activeQuestions.length - 1) {
      setIsComplete(true)
      return
    }
    setCurrentIndex((index) => index + 1)
    setSelectedAnswer(null)
  }

  const isLoading = questions === undefined && loadState === 'loading'
  const loadError = questions === undefined && loadState === 'error'

  return (
    <main className="min-h-screen bg-slate-50 px-5 py-8 text-slate-900 sm:px-8">
      <div className="mx-auto max-w-2xl">
        {!isComplete && (
          <Link
            to="/"
            className="text-sm font-medium text-indigo-700 underline-offset-4 hover:underline"
          >
            Strona główna
          </Link>
        )}

        <header className="mb-8 mt-10">
          <p className="text-sm font-semibold uppercase tracking-wide text-indigo-700">
            {mode === 'trial-exam' ? 'Egzamin próbny' : 'Sprawdź wiedzę'}
          </p>
          <h1 className="mt-2 text-3xl font-bold">
            {mode === 'trial-exam' ? 'Egzamin próbny' : 'Quiz ABCD'}
          </h1>
        </header>

        {progressSaveError && (
          <p role="alert" className="mb-4 rounded-lg border border-rose-200 bg-rose-50 p-4 text-rose-800">
            Nie udało się zapisać odpowiedzi. Wynik może nie być widoczny w postępach.
          </p>
        )}

        {isLoading ? (
          <p role="status" className="rounded-xl border border-slate-200 bg-white p-8 text-slate-600">
            Ładowanie pytań...
          </p>
        ) : loadError ? (
          <section role="alert" className="rounded-xl border border-rose-200 bg-rose-50 p-8 text-rose-800">
            <p>Nie udało się pobrać pytań.</p>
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
            <Link
              to="/"
              className="inline-flex min-h-20 w-full max-w-md items-center justify-center rounded-lg bg-indigo-700 px-6 py-4 text-center text-lg font-semibold text-white transition-colors hover:bg-indigo-800 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-700"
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
          </section>
        ) : currentQuestion ? (
          <>
            <p className="mb-3 text-right text-sm font-medium text-slate-600" aria-live="polite">
              Pytanie {currentIndex + 1} z {activeQuestions.length}
            </p>

            <QuizCard
              key={currentQuestion.id}
              question={currentQuestion.text}
              answers={answers}
              correctAnswer={currentQuestion.correctAnswer}
              selectedAnswer={selectedAnswer}
              onAnswer={selectAnswer}
            />

            {selectedAnswer !== null && (
              <button
                type="button"
                onClick={showNextQuestion}
                className="mt-4 w-full rounded-lg bg-indigo-700 px-5 py-3 font-semibold text-white transition-colors hover:bg-indigo-800 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-700"
              >
                Następne
              </button>
            )}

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
            {isIncorrectQuiz
              ? 'Nie ma co powtarzać :)'
              : 'Ten zestaw nie zawiera jeszcze żadnych pytań.'}
          </p>
        )}
      </div>
    </main>
  )
}
