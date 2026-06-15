import { apiClient } from './apiClient';

export interface QuizSubmissionRequest {
  big_five: {
    openness: number;
    conscientiousness: number;
    extraversion: number;
    agreeableness: number;
    neuroticism: number;
  };
  current_mood: string;
  scent_preferences: {
    liked_scent_families: string[];
    disliked_scent_families: string[];
    intensity_preference: string;
    tradition_preference: string;
  };
  lifestyle: {
    age_group: string;
    gender?: string;
    primary_occasion: string;
    season: string;
    fragrance_experience: string;
    allergies?: string;
  };
}

export const submitQuiz = async (data: QuizSubmissionRequest) => {
  const response = await apiClient.post('/quiz/submit', data);
  return response.data;
};

export const listQuizResponses = async () => {
  const response = await apiClient.get('/quiz/responses');
  return response.data;
};

export const getQuizResponseDetails = async (quizId: string) => {
  const response = await apiClient.get(`/quiz/responses/${quizId}`);
  return response.data;
};
