<template>
  <div>
    <el-form inline class="mb-3">
      <el-input v-model="keyword" placeholder="搜索用户名/姓名" clearable style="width:200px" @keyup.enter="load" />
      <el-button type="primary" @click="load">搜索</el-button>
      <el-button @click="openForm()">新增用户</el-button>
    </el-form>
    <el-table :data="list" border stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="username" label="用户名" />
      <el-table-column prop="real_name" label="姓名" />
      <el-table-column prop="major" label="专业" />
      <el-table-column prop="email" label="邮箱" />
      <el-table-column prop="phone" label="手机" />
      <el-table-column label="操作" width="180">
        <template #default="{ row }">
          <el-button size="small" @click="openForm(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="del(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="total, prev, pager, next" @current-change="load" class="mt-3" />
    <el-dialog v-model="dialogVisible" :title="formData.id ? '编辑用户' : '新增用户'" width="500">
      <el-form :model="formData" label-width="80px">
        <el-form-item label="用户名"><el-input v-model="formData.username" :disabled="!!formData.id" /></el-form-item>
        <el-form-item label="密码"><el-input v-model="formData.password" type="password" :placeholder="formData.id ? '不填则不修改' : '必填'" /></el-form-item>
        <el-form-item label="姓名"><el-input v-model="formData.real_name" /></el-form-item>
        <el-form-item label="专业"><el-input v-model="formData.major" /></el-form-item>
        <el-form-item label="邮箱"><el-input v-model="formData.email" /></el-form-item>
        <el-form-item label="手机"><el-input v-model="formData.phone" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { users as usersApi } from '../api/index.js'

const keyword = ref('')
const page = ref(1)
const total = ref(0)
const list = ref([])
const dialogVisible = ref(false)
const formData = reactive({ id: null, username: '', password: '', real_name: '', major: '', email: '', phone: '' })

async function load() {
  const { data } = await usersApi.list({ keyword: keyword.value, page: page.value })
  list.value = data.results
  total.value = data.count
}

function openForm(row) {
  if (row) {
    formData.id = row.id
    formData.username = row.username
    formData.real_name = row.real_name || ''
    formData.major = row.major || ''
    formData.email = row.email || ''
    formData.phone = row.phone || ''
    formData.password = ''
  } else {
    formData.id = null
    formData.username = formData.password = formData.real_name = formData.major = formData.email = formData.phone = ''
  }
  dialogVisible.value = true
}

async function save() {
  if (!formData.username) { ElMessage.warning('用户名必填'); return }
  if (!formData.id && !formData.password) { ElMessage.warning('密码必填'); return }
  try {
    if (formData.id) {
      const payload = { real_name: formData.real_name, major: formData.major, email: formData.email, phone: formData.phone }
      if (formData.password) payload.password = formData.password
      await usersApi.update(formData.id, payload)
    } else {
      await usersApi.create(formData)
    }
    ElMessage.success('保存成功')
    dialogVisible.value = false
    load()
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || '保存失败')
  }
}

async function del(id) {
  await ElMessageBox.confirm('确定删除该用户？')
  await usersApi.delete(id)
  ElMessage.success('已删除')
  load()
}

onMounted(load)
</script>

<style scoped>
.mb-3 { margin-bottom: 16px; }
.mt-3 { margin-top: 16px; }
</style>
