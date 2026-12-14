import { fetchCategoryTopicIds } from '../categories/api'
import { getSessionId } from '../../lib/session'

export interface QuizQuestion {
  id: string
  text: string
  correctAnswer: string
  wrongAnswers: [string, string, string]
}

interface QuestionApiResponse {
  items: {
    id: number
    text: string
    correct_answer: string
    wrong_answer_1: string
    wrong_answer_2: string
    wrong_answer_3: string
  }[]
}

interface IncorrectFlashcardApiResponse {
  items: {
    id: number
  }[]
}

interface SingleQuestionApiResponse {
  id: number
  text: string
  correct_answer: string
  wrong_answer_1: string
  wrong_answer_2: string
  wrong_answer_3: string
}

const apiBaseUrl = (import.meta.env.VITE_API_BASE_URL ?? '').replace(/\/$/, '')

function mapQuestion(item: QuestionApiResponse['items'][number] | SingleQuestionApiResponse): QuizQuestion {
  return {
    id: String(item.id),
    text: item.text,
    correctAnswer: item.correct_answer,
    wrongAnswers: [item.wrong_answer_1, item.wrong_answer_2, item.wrong_answer_3],
  }
}

async function fetchQuestionList(path: string, signal?: AbortSignal): Promise<QuizQuestion[]> {
  const response = await fetch(`${apiBaseUrl}${path}`, { signal })
  if (!response.ok) {
    throw new Error(`Questions request failed with status ${response.status}`)
  }
  const data = await response.json() as QuestionApiResponse
  return data.items.map(mapQuestion)
}

export function fetchQuizQuestions(topicId?: number, signal?: AbortSignal): Promise<QuizQuestion[]> {
  const path = topicId === undefined
    ? '/api/questions/'
    : `/api/questions/topic/${encodeURIComponent(topicId)}`
  return fetchQuestionList(path, signal)
}

export async function fetchCategoryQuizQuestions(categoryId: number, signal?: AbortSignal): Promise<QuizQuestion[]> {
  const topicIds = await fetchCategoryTopicIds(categoryId)
  const questionsByTopic = await Promise.all(
    topicIds.map((topicId) => fetchQuizQuestions(topicId, signal)),
  )
  return questionsByTopic.flat()
}

function sessionHeaders(): HeadersInit | undefined {
  const sessionId = getSessionId()
  return sessionId === null ? undefined : { 'Session-Id': String(sessionId) }
}

async function fetchIncorrectQuestions(path: string, signal?: AbortSignal): Promise<QuizQuestion[]> {
  const response = await fetch(`${apiBaseUrl}${path}`, {
    signal,
    headers: sessionHeaders(),
  })
  if (!response.ok) {
    throw new Error(`Incorrect questions request failed with status ${response.status}`)
  }

  const data = await response.json() as IncorrectFlashcardApiResponse
  const questions = await Promise.all(
    data.items.map(async (item) => {
      const questionResponse = await fetch(`${apiBaseUrl}/api/questions/${encodeURIComponent(item.id)}`, { signal })
      if (!questionResponse.ok) {
        throw new Error(`Question request failed with status ${questionResponse.status}`)
      }
      return mapQuestion(await questionResponse.json() as SingleQuestionApiResponse)
    }),
  )
  return questions
}

export function fetchIncorrectQuizQuestions(signal?: AbortSignal): Promise<QuizQuestion[]> {
  return fetchIncorrectQuestions('/api/flashcards/incorrect', signal)
}

export function fetchIncorrectCategoryQuizQuestions(categoryId: number, signal?: AbortSignal): Promise<QuizQuestion[]> {
  return fetchIncorrectQuestions(`/api/flashcards/incorrect/category/${encodeURIComponent(categoryId)}`, signal)
}

export function fetchIncorrectTopicQuizQuestions(topicId: number, signal?: AbortSignal): Promise<QuizQuestion[]> {
  return fetchIncorrectQuestions(`/api/flashcards/incorrect/topic/${encodeURIComponent(topicId)}`, signal)
}
