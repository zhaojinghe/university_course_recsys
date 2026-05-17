import axios from 'axios'

const api = axios.create({
  baseURL: '/api/admin',
  withCredentials: true,
  headers: { 'Content-Type': 'application/json' },
})

api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response && err.response.status === 401) {
      window.location.href = '/#/login'
    }
    return Promise.reject(err)
  }
)

export const auth = {
  login: (data) => api.post('/auth/login/', data),
  logout: () => api.post('/auth/logout/'),
  whoami: () => api.get('/auth/whoami/'),
}

export const users = {
  list: (params) => api.get('/users/', { params }),
  create: (data) => api.post('/users/', data),
  get: (id) => api.get(`/users/${id}/`),
  update: (id, data) => api.put(`/users/${id}/`, data),
  delete: (id) => api.delete(`/users/${id}/`),
}

export const courseTypes = {
  list: () => api.get('/course-types/'),
  create: (data) => api.post('/course-types/', data),
  update: (id, data) => api.put(`/course-types/${id}/`, data),
  delete: (id) => api.delete(`/course-types/${id}/`),
}

export const courses = {
  list: (params) => api.get('/courses/', { params }),
  create: (data) => api.post('/courses/', data),
  get: (id) => api.get(`/courses/${id}/`),
  update: (id, data) => api.put(`/courses/${id}/`, data),
  delete: (id) => api.delete(`/courses/${id}/`),
}

export const progress = {
  list: (params) => api.get('/progress/', { params }),
}

export const reviews = {
  list: (params) => api.get('/reviews/', { params }),
  delete: (id) => api.delete(`/reviews/${id}/`),
}

export const posts = {
  list: (params) => api.get('/posts/', { params }),
  get: (id) => api.get(`/posts/${id}/`),
  delete: (id) => api.delete(`/posts/${id}/`),
}

export const replies = {
  list: (params) => api.get('/replies/', { params }),
  delete: (id) => api.delete(`/replies/${id}/`),
}

export const exams = {
  list: (params) => api.get('/exams/', { params }),
  create: (data) => api.post('/exams/', data),
  get: (id) => api.get(`/exams/${id}/`),
  update: (id, data) => api.put(`/exams/${id}/`, data),
  delete: (id) => api.delete(`/exams/${id}/`),
  questions: (examId) => api.get(`/exams/${examId}/questions/`),
  createQuestion: (examId, data) => api.post(`/exams/${examId}/questions/`, data),
  updateQuestion: (examId, qId, data) => api.put(`/exams/${examId}/questions/${qId}/`, data),
  deleteQuestion: (examId, qId) => api.delete(`/exams/${examId}/questions/${qId}/`),
  records: (params) => api.get('/exam-records/', { params }),
}

export const dashboard = {
  stats: () => api.get('/dashboard/'),
}

export const configs = {
  list: () => api.get('/configs/'),
  create: (data) => api.post('/configs/', data),
  update: (id, data) => api.put(`/configs/${id}/`, data),
  delete: (id) => api.delete(`/configs/${id}/`),
}

export const upload = {
  image: (file) => {
    const form = new FormData()
    form.append('file', file)
    return api.post('/upload/', form, { headers: { 'Content-Type': 'multipart/form-data' } })
  },
}

export default api
