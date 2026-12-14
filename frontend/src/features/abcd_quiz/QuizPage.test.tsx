import { afterEach, describe, expect, it, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { MemoryRouter, Route, Routes } from 'react-router-dom'
import QuizPage from './QuizPage'

const questions = [
  {
    id: '1',
    text: 'Pierwsze pytanie',
    correctAnswer: 'A1',
    wrongAnswers: ['B1', 'C1', 'D1'] as [string, string, string],
  },
]

afterEach(() => {
  localStorage.clear()
  vi.unstubAllGlobals()
  vi.restoreAllMocks()
})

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

  it('zapisuje poprawność odpowiedzi na pytanie', async () => {
    const user = userEvent.setup()
    localStorage.setItem('app_session', '17')
    const fetchMock = vi.fn().mockResolvedValue({ ok: true, status: 204 })
    vi.stubGlobal('fetch', fetchMock)

    render(
      <MemoryRouter>
        <QuizPage questions={questions} />
      </MemoryRouter>,
    )

    await user.click(screen.getByRole('button', { name: 'B1' }))

    expect(fetchMock).toHaveBeenCalledWith('/api/question-progress/1', expect.objectContaining({
      method: 'PUT',
      body: JSON.stringify({ last_is_correct: false }),
    }))
  })

  it('pokazuje błąd zapisu bez blokowania przejścia dalej', async () => {
    const user = userEvent.setup()
    localStorage.setItem('app_session', '17')
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue({ ok: false, status: 500 }))

    render(
      <MemoryRouter>
        <QuizPage questions={questions} />
      </MemoryRouter>,
    )

    await user.click(screen.getByRole('button', { name: 'A1' }))
    expect(await screen.findByRole('alert')).toHaveTextContent('Nie udało się zapisać odpowiedzi.')
    await user.click(screen.getByRole('button', { name: 'Następne' }))

    expect(screen.getByRole('link', { name: 'Powrót do strony głównej' })).toBeInTheDocument()
  })

  it('pokazuje pusty stan', () => {
    render(
      <MemoryRouter>
        <QuizPage questions={[]} />
      </MemoryRouter>,
    )

    expect(screen.getByText('Ten zestaw nie zawiera jeszcze żadnych pytań.')).toBeInTheDocument()
  })

  it('pokazuje komunikat, gdy nie ma pytań do powtórki', () => {
    render(
      <MemoryRouter initialEntries={['/quiz/incorrect']}>
        <Routes>
          <Route path="/quiz/incorrect" element={<QuizPage questions={[]} />} />
        </Routes>
      </MemoryRouter>,
    )

    expect(screen.getByText('Nie ma co powtarzać :)')).toBeInTheDocument()
  })
})
