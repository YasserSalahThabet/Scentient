import { create } from 'zustand';
import { setAuthToken } from '../api/apiClient';

export type ScentTradition = 'western' | 'eastern' | 'fusion';

interface User {
  id: string;
  email: string;
}

interface QuizState {
  answers: Record<string, any>;
  tradition: ScentTradition;
  user: User | null;
  token: string | null;
  setAnswer: (questionId: string, answer: any) => void;
  setTradition: (tradition: ScentTradition) => void;
  setAuth: (user: User, token: string) => void;
  logout: () => void;
  resetQuiz: () => void;
}

export const useQuizStore = create<QuizState>((set) => ({
  answers: {},
  tradition: 'western',
  user: null,
  token: null,
  setAnswer: (questionId, answer) =>
    set((state) => ({
      answers: { ...state.answers, [questionId]: answer },
    })),
  setTradition: (tradition) => set({ tradition }),
  setAuth: (user, token) => {
    setAuthToken(token);
    set({ user, token });
  },
  logout: () => {
    setAuthToken(null);
    set({ user: null, token: null, answers: {} });
  },
  resetQuiz: () => set({ answers: {} }),
}));
