import { useLayoutEffect, useRef } from 'react'
import { fitTextToContainer } from '../flashcards/fit-text'

interface QuizCardProps {
  question: string
  answers: string[]
  correctAnswer: string
  selectedAnswer: string | null
  onAnswer: (answer: string) => void
}

const answerColors = [
  'border-blue-700 bg-blue-700 hover:bg-blue-800 focus-visible:outline-blue-700',
  'border-amber-500 bg-amber-500 hover:bg-amber-600 focus-visible:outline-amber-500',
  'border-violet-700 bg-violet-700 hover:bg-violet-800 focus-visible:outline-violet-700',
  'border-sky-700 bg-sky-700 hover:bg-sky-800 focus-visible:outline-sky-700',
]

function FittedText({ text }: { text: string }) {
  const containerRef = useRef<HTMLDivElement>(null)
  const textRef = useRef<HTMLSpanElement>(null)

  useLayoutEffect(() => {
    const container = containerRef.current
    const content = textRef.current
    if (!container || !content) return

    const fit = () => fitTextToContainer(content, container)
    fit()

    if (typeof ResizeObserver === 'undefined') return
    const observer = new ResizeObserver(fit)
    observer.observe(container)
    return () => observer.disconnect()
  }, [text])

  return (
    <div ref={containerRef} className="flex min-h-0 flex-1 items-center justify-center overflow-hidden">
      <span className="block max-h-full w-full overflow-hidden text-center font-semibold leading-tight" style={{ fontSize: '24px' }}>
        {text}
      </span>
    </div>
  )
}

export default function QuizCard({ question, answers, correctAnswer, selectedAnswer, onAnswer }: QuizCardProps) {
  const isAnswered = selectedAnswer !== null
  const cardColor = !isAnswered
    ? 'border-slate-200 bg-white text-slate-900'
    : selectedAnswer === correctAnswer
      ? 'border-emerald-300 bg-emerald-100 text-emerald-950'
      : 'border-rose-300 bg-rose-100 text-rose-950'

  return (
    <div className="space-y-4">
      <div
        aria-label="Pytanie quizowe"
        className={`flex h-[min(60vh,28rem)] min-h-72 flex-col rounded-xl border p-6 shadow-sm sm:p-8 ${cardColor}`}
      >
        <span className="text-sm font-semibold uppercase tracking-wide text-indigo-700">
          Pytanie
        </span>
        <FittedText text={question} />
      </div>

      <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
        {answers.map((answer, index) => {
          let stateClasses = answerColors[index]
          if (isAnswered) {
            if (answer === correctAnswer) {
              stateClasses = 'border-emerald-700 bg-emerald-700 text-white'
            } else if (answer === selectedAnswer) {
              stateClasses = 'border-rose-700 bg-rose-700 text-white'
            } else {
              stateClasses = 'border-slate-300 bg-slate-200 text-slate-500'
            }
          }

          return (
            <button
              key={answer}
              type="button"
              onClick={() => onAnswer(answer)}
              disabled={isAnswered}
              className={`min-h-16 rounded-lg border-2 px-5 py-3 font-semibold text-white transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 disabled:cursor-default disabled:opacity-100 ${stateClasses}`}
            >
              {answer}
            </button>
          )
        })}
      </div>
    </div>
  )
}
