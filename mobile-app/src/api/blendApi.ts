import { apiClient } from './apiClient';

export const listBlends = async () => {
  const response = await apiClient.get('/blends/');
  return response.data;
};

export const getBlendDetails = async (blendId: string) => {
  const response = await apiClient.get(`/blends/${blendId}`);
  return response.data;
};

export const rateBlend = async (blendId: string, rating: number) => {
  const response = await apiClient.post(`/blends/${blendId}/rate`, { rating });
  return response.data;
};

export const favoriteBlend = async (blendId: string) => {
  const response = await apiClient.post(`/blends/${blendId}/favorite`);
  return response.data;
};

export const deleteBlend = async (blendId: string) => {
  const response = await apiClient.delete(`/blends/${blendId}`);
  return response.data;
};
