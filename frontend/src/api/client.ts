import axios from 'axios';
import type { InternalAxiosRequestConfig } from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
});

api.interceptors.request.use((config: InternalAxiosRequestConfig) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default api;

export const endpoints = {
  auth: {
    login: '/auth/login',
    register: '/auth/register',
  },
  users: {
    detail: (id: number) => `/users/${id}`,
  },
  products: {
    list: '/products',
    detail: (id: number) => `/products/${id}`,
  },
  recommendations: {
    user: (userId: number) => `/recommendations/${userId}`,
    similar: (userId: number, productId: number) => `/recommendations/${userId}/similar/${productId}`,
  },
  search: {
    image: '/search/image',
  },
  events: {
    log: '/events',
  },
  offers: {
    user: (userId: number) => `/offers/${userId}`,
  },
  alerts: {
    preferences: (userId: number) => `/alerts/preferences/${userId}`,
  },
  feedback: {
    record: '/feedback',
  },
  admin: {
    products: '/admin/products',
  }
};
