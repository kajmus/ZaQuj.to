import { fetchCategoryTopicIds } from '../categories/api'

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

const apiBaseUrl = (import.meta.env.VITE_API_BASE_URL ?? '').replace(/\/$/, '')

function mapQuestion(item: QuestionApiResponse['items'][number]): QuizQuestion {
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
