import { describe, expect, it } from 'vitest'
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
})
