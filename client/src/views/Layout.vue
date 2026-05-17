<template>
  <el-container class="layout">
    <el-aside width="220px" class="aside">
      <div class="logo">课程推荐 · 管理端</div>
      <el-menu :default-active="$route.path" router>
        <el-menu-item index="/">仪表盘</el-menu-item>
        <el-menu-item index="/users">用户管理</el-menu-item>
        <el-menu-item index="/course-types">课程类型</el-menu-item>
        <el-menu-item index="/courses">课程管理</el-menu-item>
        <el-menu-item index="/progress">学习进度</el-menu-item>
        <el-menu-item index="/reviews">课程评价</el-menu-item>
        <el-menu-item index="/community">互动交流</el-menu-item>
        <el-menu-item index="/exams">考试管理</el-menu-item>
        <el-menu-item index="/system">系统管理</el-menu-item>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header class="header">
        <span class="title">{{ currentTitle }}</span>
        <el-button type="danger" size="small" @click="logout">退出</el-button>
      </el-header>
      <el-main class="main">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { auth } from '../api/index.js'

const route = useRoute()
const router = useRouter()

const titles = {
  '/': '仪表盘',
  '/users': '用户管理',
  '/course-types': '课程类型',
  '/courses': '课程管理',
  '/progress': '学习进度',
  '/reviews': '课程评价',
  '/community': '互动交流',
  '/exams': '考试管理',
  '/system': '系统管理',
}

const currentTitle = computed(() => titles[route.path] || '管理')

async function logout() {
  try {
    await auth.logout()
    router.push('/login')
  } catch (e) {
    router.push('/login')
  }
}
</script>

<style scoped>
.layout { height: 100vh; }
.aside { background: #1a365d; }
.logo { color: #fff; padding: 20px; font-weight: bold; text-align: center; }
.el-menu { border-right: none; background: transparent; }
.el-menu-item { color: rgba(255,255,255,0.9); }
.el-menu-item.is-active { background: rgba(255,255,255,0.15); color: #fff; }
.header { display: flex; align-items: center; justify-content: space-between; background: #fff; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }
.title { font-size: 18px; }
.main { background: #f5f7fa; overflow: auto; }
</style>
