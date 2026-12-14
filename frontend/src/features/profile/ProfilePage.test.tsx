import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import { MemoryRouter, Route, Routes } from 'react-router-dom'
import { startSession } from '../../lib/session'
import ProfilePage from './ProfilePage'

function jsonResponse(data: unknown, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'Content-Type': 'application/json' },
  })
}

function renderProfilePage() {
  return render(
    <MemoryRouter initialEntries={['/profile']}>
      <Routes>
        <Route path="/profile" element={<ProfilePage />} />
      </Routes>
    </MemoryRouter>,
  )
}

describe('ProfilePage', () => {
  beforeEach(() => {
    localStorage.clear()
    startSession(42)
    vi.stubGlobal('fetch', vi.fn())
  })

  afterEach(() => {
    vi.unstubAllGlobals()
  })

  it('calculates the share of the question bank currently flagged incorrect', async () => {
    const fetchMock = vi.mocked(fetch)
    fetchMock.mockImplementation(async (input) => {
      const url = String(input)
      if (url.endsWith('/auth/me')) return jsonResponse({ id_user: 7, login: 'ola' })
      if (url.endsWith('/questions/')) return jsonResponse({ items: [], total: 20 })
      if (url.endsWith('/flashcards/incorrect')) return jsonResponse({ items: [], total: 3 })
      return jsonResponse({}, 404)
    })

    renderProfilePage()

    expect(await screen.findByText('15%')).toBeInTheDocument()
    expect(screen.getByText('3 z 20 pytań w całej bazie')).toBeInTheDocument()
    expect(screen.getByText(/to odsetek całej bazy, a nie skuteczność odpowiedzi/i)).toBeInTheDocument()
    expect(screen.getByText(/fiszki i quiz współdzielą ostatni zapisany wynik pytania/i)).toBeInTheDocument()
    expect(await screen.findByText(/zalogowano jako ola/i)).toBeInTheDocument()
    expect(screen.getByText(/egzaminy próbne/i)).toBeInTheDocument()

    expect(fetchMock).toHaveBeenCalledWith(
      'http://localhost:8000/api/questions/',
      { headers: { 'Session-Id': '42' } },
    )
    expect(fetchMock).toHaveBeenCalledWith(
      'http://localhost:8000/api/flashcards/incorrect',
      { headers: { 'Session-Id': '42' } },
    )
  })

  it('shows zero percent when the question bank is empty', async () => {
    vi.mocked(fetch).mockImplementation(async (input) => {
      const url = String(input)
      if (url.endsWith('/auth/me')) return jsonResponse({ id_user: 7, login: 'ola' })
      if (url.endsWith('/questions/')) return jsonResponse({ items: [], total: 0 })
      if (url.endsWith('/flashcards/incorrect')) return jsonResponse({ items: [], total: 0 })
      return jsonResponse({}, 404)
    })

    renderProfilePage()

    expect(await screen.findByText('0%')).toBeInTheDocument()
    expect(screen.getByText('0 z 0 pytań w całej bazie')).toBeInTheDocument()
  })

  it('shows an error when the incorrect-question request fails', async () => {
    vi.mocked(fetch).mockImplementation(async (input) => {
      const url = String(input)
      if (url.endsWith('/auth/me')) return jsonResponse({ id_user: 7, login: 'ola' })
      if (url.endsWith('/questions/')) return jsonResponse({ items: [], total: 20 })
      if (url.endsWith('/flashcards/incorrect')) return jsonResponse({ detail: 'Unavailable' }, 500)
      return jsonResponse({}, 404)
    })

    renderProfilePage()

    expect(await screen.findByRole('alert')).toHaveTextContent('Nie udało się pobrać statystyk nauki.')
    expect(screen.queryByText(/%$/)).not.toBeInTheDocument()
  })
})
