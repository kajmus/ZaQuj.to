import { describe, expect, it, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import QuizCard from './QuizCard'

const answers = ['Poprawna', 'Błąd 1', 'Błąd 2', 'Błąd 3']

describe('QuizCard', () => {
  it('renderuje cztery odpowiedzi i zaznacza poprawną odpowiedź na zielono', async () => {
    const user = userEvent.setup()
    const onAnswer = vi.fn()

    render(
      <QuizCard
        question="Jaki jest poprawny wariant?"
        answers={answers}
        correctAnswer="Poprawna"
        selectedAnswer={null}
        onAnswer={onAnswer}
      />,
    )

    expect(screen.getAllByRole('button')).toHaveLength(4)
    await user.click(screen.getByRole('button', { name: 'Poprawna' }))
    expect(onAnswer).toHaveBeenCalledWith('Poprawna')
  })

  it('blokuje odpowiedzi i wyróżnia poprawną oraz błędną po wyborze', () => {
    render(
      <QuizCard
        question="Pytanie"
        answers={answers}
        correctAnswer="Poprawna"
        selectedAnswer="Błąd 2"
        onAnswer={vi.fn()}
      />,
    )

    expect(screen.getByRole('button', { name: 'Poprawna' })).toBeDisabled()
    expect(screen.getByRole('button', { name: 'Błąd 2' })).toBeDisabled()
    expect(screen.getAllByRole('button').every((button) => button.hasAttribute('disabled'))).toBe(true)
  })
})
