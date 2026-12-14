import { afterEach, describe, expect, it, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { MemoryRouter } from 'react-router-dom'
import TrialExamPage from './TrialExamPage'
import type { FlashcardData } from './Flashcard'

const cards: FlashcardData[] = ['A', 'B', 'C', 'D'].map((letter) => ({
  id: letter,
  frontText: `Pytanie ${letter}`,
  backText: `Odpowiedź ${letter}`,
}))

afterEach(() => vi.restoreAllMocks())

describe('TrialExamPage', () => {
  it('presents three randomized flashcards and records correct and incorrect ratings', async () => {
    const user = userEvent.setup()
    vi.spyOn(Math, 'random').mockReturnValue(0)

    render(
      <MemoryRouter>
        <TrialExamPage cards={cards} />
      </MemoryRouter>,
    )

    const shown: string[] = []
    for (const rating of ['Dobrze', 'Źle', 'Dobrze']) {
      const currentCard = cards.find((card) => screen.queryByText(card.frontText) !== null)
      expect(currentCard).toBeDefined()
      if (!currentCard) throw new Error('Expected a flashcard in the trial exam')
      shown.push(currentCard.frontText)

      await user.click(screen.getByRole('button', { name: 'Sprawdź' }))
      await user.click(screen.getByRole('button', { name: rating }))
    }

    expect(shown).toEqual(['Pytanie B', 'Pytanie C', 'Pytanie D'])
    expect(screen.getByText('Poprawne: 2')).toBeInTheDocument()
    expect(screen.getByText('Niepoprawne: 1')).toBeInTheDocument()
    expect(screen.getByRole('heading', { name: 'Egzamin próbny z fiszek' })).toBeInTheDocument()
  })
})
