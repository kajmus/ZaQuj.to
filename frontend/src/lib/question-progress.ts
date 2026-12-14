import { getSessionId } from './session'

const apiBaseUrl = (import.meta.env.VITE_API_BASE_URL ?? '').replace(/\/$/, '')

export async function saveQuestionProgress(
  questionId: string | number,
  lastIsCorrect: boolean,
): Promise<void> {
  const numericQuestionId = Number(questionId)
  if (!Number.isInteger(numericQuestionId) || numericQuestionId <= 0) {
    throw new Error('Nieprawidłowy identyfikator pytania.')
  }

  const sessionId = getSessionId()
  if (sessionId === null) {
    throw new Error('Brak aktywnej sesji użytkownika.')
  }

  const response = await fetch(`${apiBaseUrl}/api/question-progress/${numericQuestionId}`, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
      'Session-Id': String(sessionId),
    },
    body: JSON.stringify({ last_is_correct: lastIsCorrect }),
  })

  if (!response.ok) {
    throw new Error(`Nie udało się zapisać odpowiedzi (HTTP ${response.status}).`)
  }
}
