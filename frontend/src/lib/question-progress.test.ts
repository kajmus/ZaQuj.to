import { afterEach, describe, expect, it, vi } from 'vitest'
import { saveQuestionProgress } from './question-progress'

afterEach(() => {
  localStorage.clear()
  vi.unstubAllGlobals()
})

describe('saveQuestionProgress', () => {
  it('sends the latest result with the authenticated session and accepts 204', async () => {
    localStorage.setItem('app_session', '17')
    const fetchMock = vi.fn().mockResolvedValue({ ok: true, status: 204 })
    vi.stubGlobal('fetch', fetchMock)

    await expect(saveQuestionProgress('42', false)).resolves.toBeUndefined()

    expect(fetchMock).toHaveBeenCalledWith('/api/question-progress/42', {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Session-Id': '17',
      },
      body: JSON.stringify({ last_is_correct: false }),
    })
  })

  it('rejects invalid IDs and missing sessions without making a request', async () => {
    const fetchMock = vi.fn()
    vi.stubGlobal('fetch', fetchMock)

    await expect(saveQuestionProgress('one', true)).rejects.toThrow('Nieprawidłowy identyfikator')
    await expect(saveQuestionProgress(42, true)).rejects.toThrow('Brak aktywnej sesji')
    expect(fetchMock).not.toHaveBeenCalled()
  })

  it('rejects failed responses', async () => {
    localStorage.setItem('app_session', '17')
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue({ ok: false, status: 401 }))

    await expect(saveQuestionProgress(42, true)).rejects.toThrow('HTTP 401')
  })
})