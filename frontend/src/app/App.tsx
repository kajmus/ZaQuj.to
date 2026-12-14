import { BrowserRouter, Routes, Route } from 'react-router-dom'
import HomePage from '../features/home/HomePage'
import DummyPage from '../features/dummy/DummyPage'
import FlashcardsPage from '../features/flashcards/FlashcardsPage'
import CategoriesPage from '../features/categories/CategoriesPage'
import TopicsPage from '../features/categories/TopicsPage'
import TopicPage from '../features/categories/TopicPage'
import CategoryAllPage from '../features/categories/CategoryAllPage'
import { CounterProvider } from '../features/state-demo/CounterContext'
import AuthPage from '../features/auth/AuthPage'
import RequireAuth from './RequireAuth'
import AllQuestionsPage from '../features/home/AllQuestionsPage'
import QuizPage from '../features/abcd_quiz/QuizPage'
import TrialExamPage from '../features/flashcards/TrialExamPage'

export default function App() {
  return (
    <CounterProvider>
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/all" element={<AllQuestionsPage />} />
        <Route path="/login" element={<AuthPage />} />
        <Route element={<RequireAuth />}>
          <Route path="/dummy" element={<DummyPage />} />
          <Route path="/categories" element={<CategoriesPage />} />
          <Route path="/categories/:categoryId/topics" element={<TopicsPage />} />
          <Route path="/categories/:categoryId/all" element={<CategoryAllPage />} />
          <Route path="/topics/:topicId" element={<TopicPage />} />
          <Route path="/flashcards" element={<FlashcardsPage />} />
          <Route path="/flashcards/topic/:topicId" element={<FlashcardsPage />} />
          <Route path="/flashcards/category/:categoryId" element={<FlashcardsPage />} />
          <Route path="/quiz" element={<QuizPage />} />
          <Route path="/trial-exam" element={<TrialExamPage />} />
          <Route path="/trial-exam/repeat/:attemptId" element={<TrialExamPage />} />
          <Route path="/quiz/topic/:topicId" element={<QuizPage />} />
          <Route path="/quiz/category/:categoryId" element={<QuizPage />} />
          <Route path="/quiz/incorrect" element={<QuizPage />} />
          <Route path="/quiz/incorrect/topic/:topicId" element={<QuizPage />} />
          <Route path="/quiz/incorrect/category/:categoryId" element={<QuizPage />} />
          </Route>
      </Routes>
    </BrowserRouter>
    </CounterProvider>
  )
}
