<template>
  <div>
    <el-form inline class="mb-3">
      <el-input v-model="keyword" placeholder="用户名/课程名" clearable style="width:180px" @keyup.enter="load" />
      <el-button type="primary" @click="load">搜索</el-button>
    </el-form>
    <el-table :data="list" border stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="username" label="用户" width="120" />
      <el-table-column prop="course_name" label="课程" />
      <el-table-column prop="progress_percent" label="进度%" width="100" />
      <el-table-column prop="study_minutes" label="学习分钟" width="100" />
      <el-table-column prop="last_study_time" label="最近学习" width="160" />
    </el-table>
    <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="total, prev, pager, next" @current-change="load" class="mt-3" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { progress } from '../api/index.js'

const keyword = ref('')
const page = ref(1)
const total = ref(0)
const list = ref([])

async function load() {
  const { data } = await progress.list({ keyword: keyword.value, page: page.value })
  list.value = data.results
  total.value = data.count
}

onMounted(load)
</script>

<style scoped>
.mb-3 { margin-bottom: 16px; }
.mt-3 { margin-top: 16px; }
</style>
