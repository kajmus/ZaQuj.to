import { getSessionId } from '../../lib/session'
import type { FlashcardData } from './Flashcard'

const apiBaseUrl = (import.meta.env.VITE_API_BASE_URL ?? '').replace(/\/$/, '')

function sessionHeaders(json = false): HeadersInit {
  const sessionId = getSessionId()
  if (sessionId === null) throw new Error('Brak aktywnej sesji użytkownika.')
  return {
    ...(json ? { 'Content-Type': 'application/json' } : {}),
    'Session-Id': String(sessionId),
  }
}

async function ensureOk(response: Response): Promise<void> {
  if (!response.ok) throw new Error(`Trial exam request failed (${response.status})`)
}

export async function createTrialExam(): Promise<number> {
  const response = await fetch(`${apiBaseUrl}/api/trial-exams`, {
    method: 'POST',
    headers: sessionHeaders(),
  })
  await ensureOk(response)
  const data = await response.json() as { id_testu: number }
  return data.id_testu
}

export async function saveTrialExamAnswer(
  attemptId: number,
  questionId: string,
  isCorrect: boolean,
): Promise<void> {
  const response = await fetch(
    `${apiBaseUrl}/api/trial-exams/${attemptId}/answers/${encodeURIComponent(questionId)}`,
    {
      method: 'PUT',
      headers: sessionHeaders(true),
      body: JSON.stringify({ is_correct: isCorrect }),
    },
  )
  await ensureOk(response)
}

export async function finishTrialExam(attemptId: number): Promise<void> {
  const response = await fetch(`${apiBaseUrl}/api/trial-exams/${attemptId}/finish`, {
    method: 'POST',
    headers: sessionHeaders(),
  })
  await ensureOk(response)
}

export async function fetchFailedTrialExamCards(attemptId: number): Promise<FlashcardData[]> {
  const response = await fetch(
    `${apiBaseUrl}/api/trial-exams/${attemptId}/failed-flashcards`,
    { headers: sessionHeaders() },
  )
  await ensureOk(response)
  const data = await response.json() as { items: FlashcardData[] }
  return data.items.map((item) => ({ ...item, id: String(item.id) }))
}
