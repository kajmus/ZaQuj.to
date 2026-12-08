import { afterEach, describe, expect, it, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { MemoryRouter } from 'react-router-dom'
import QuizPage from './QuizPage'

const questions = [
  {
    id: '1',
    text: 'Pierwsze pytanie',
    correctAnswer: 'A1',
    wrongAnswers: ['B1', 'C1', 'D1'] as [string, string, string],
  },
]

afterEach(() => vi.restoreAllMocks())

describe('QuizPage', () => {
  it('zlicza poprawną odpowiedź i pokazuje podsumowanie', async () => {
    const user = userEvent.setup()

    render(
      <MemoryRouter>
        <QuizPage questions={questions} />
      </MemoryRouter>,
    )

    expect(screen.getByText('Pierwsze pytanie')).toBeInTheDocument()
    await user.click(screen.getByRole('button', { name: 'A1' }))
    expect(screen.getByText('Poprawne: 1')).toBeInTheDocument()

    await user.click(screen.getByRole('button', { name: 'Następne' }))
    expect(screen.getByRole('link', { name: 'Powrót do strony głównej' })).toHaveAttribute('href', '/')
    expect(screen.getByText('Poprawne: 1')).toBeInTheDocument()
    expect(screen.getByText('Niepoprawne: 0')).toBeInTheDocument()
  })

  it('pokazuje pusty stan', () => {
    render(
      <MemoryRouter>
        <QuizPage questions={[]} />
      </MemoryRouter>,
    )

    expect(screen.getByText('Ten zestaw nie zawiera jeszcze żadnych pytań.')).toBeInTheDocument()
  })

  it('losuje trzy różne pytania z całej puli w trybie egzaminu próbnego', async () => {
    const user = userEvent.setup()
    vi.spyOn(Math, 'random').mockReturnValue(0)
    const trialQuestions = ['A', 'B', 'C', 'D', 'E'].map((letter) => ({
      id: letter,
      text: `Pytanie ${letter}`,
      correctAnswer: `Odpowiedź ${letter}`,
      wrongAnswers: [`Błędna ${letter}1`, `Błędna ${letter}2`, `Błędna ${letter}3`] as [string, string, string],
    }))

    render(
      <MemoryRouter>
        <QuizPage questions={trialQuestions} mode="trial-exam" />
      </MemoryRouter>,
    )

    expect(screen.getByRole('heading', { name: 'Egzamin próbny ABCD' })).toBeInTheDocument()
    expect(screen.getByText('Pytanie 1 z 3')).toBeInTheDocument()

    const shownQuestions: string[] = []
    for (let index = 0; index < 3; index += 1) {
      const currentQuestion = trialQuestions.find((question) =>
        screen.queryByText(question.text) !== null,
      )
      expect(currentQuestion).toBeDefined()
      if (!currentQuestion) throw new Error('Expected a trial exam question')

      shownQuestions.push(currentQuestion.text)
      await user.click(screen.getByRole('button', { name: currentQuestion.correctAnswer }))
      await user.click(screen.getByRole('button', { name: 'Następne' }))
    }

    expect(new Set(shownQuestions).size).toBe(3)
    expect(shownQuestions.every((question) => trialQuestions.some((item) => item.text === question))).toBe(true)
    expect(shownQuestions).toEqual(['Pytanie B', 'Pytanie C', 'Pytanie D'])
    expect(screen.getByText('Poprawne: 3')).toBeInTheDocument()
    expect(screen.getByText('Niepoprawne: 0')).toBeInTheDocument()
  })
})
