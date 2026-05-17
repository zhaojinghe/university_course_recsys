import { createRouter, createWebHashHistory } from 'vue-router'
import Layout from '../views/Layout.vue'

const routes = [
  { path: '/login', name: 'Login', component: () => import('../views/Login.vue'), meta: { public: true } },
  {
    path: '/',
    component: Layout,
    children: [
      { path: '', name: 'Dashboard', component: () => import('../views/Dashboard.vue') },
      { path: 'users', name: 'Users', component: () => import('../views/Users.vue') },
      { path: 'course-types', name: 'CourseTypes', component: () => import('../views/CourseTypes.vue') },
      { path: 'courses', name: 'Courses', component: () => import('../views/Courses.vue') },
      { path: 'progress', name: 'Progress', component: () => import('../views/Progress.vue') },
      { path: 'reviews', name: 'Reviews', component: () => import('../views/Reviews.vue') },
      { path: 'community', name: 'Community', component: () => import('../views/Community.vue') },
      { path: 'exams', name: 'Exams', component: () => import('../views/Exams.vue') },
      { path: 'system', name: 'System', component: () => import('../views/System.vue') },
    ],
  },
]

const router = createRouter({ history: createWebHashHistory(), routes })

router.beforeEach(async (to, from, next) => {
  if (to.meta.public) return next()
  try {
    const { auth } = await import('../api/index.js')
    await auth.whoami()
    next()
  } catch {
    if (to.path !== '/login') next({ path: '/login' })
    else next()
  }
})

export default router
