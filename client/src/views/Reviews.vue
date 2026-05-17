<template>
  <div>
    <el-form inline class="mb-3">
      <el-input v-model="keyword" placeholder="评价内容" clearable style="width:180px" @keyup.enter="load" />
      <el-button type="primary" @click="load">搜索</el-button>
    </el-form>
    <el-table :data="list" border stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="username" label="用户" width="100" />
      <el-table-column prop="course_name" label="课程" width="140" />
      <el-table-column prop="rating" label="评分" width="80" />
      <el-table-column prop="content" label="内容" show-overflow-tooltip />
      <el-table-column prop="create_time" label="时间" width="160" />
      <el-table-column label="操作" width="100">
        <template #default="{ row }">
          <el-button size="small" type="danger" @click="del(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="total, prev, pager, next" @current-change="load" class="mt-3" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { reviews } from '../api/index.js'

const keyword = ref('')
const page = ref(1)
const total = ref(0)
const list = ref([])

async function load() {
  const { data } = await reviews.list({ keyword: keyword.value, page: page.value })
  list.value = data.results
  total.value = data.count
}

async function del(id) {
  await ElMessageBox.confirm('确定删除该评价？')
  await reviews.delete(id)
  ElMessage.success('已删除')
  load()
}

onMounted(load)
</script>

<style scoped>
.mb-3 { margin-bottom: 16px; }
.mt-3 { margin-top: 16px; }
</style>
