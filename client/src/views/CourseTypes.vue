<template>
  <div>
    <el-button type="primary" class="mb-3" @click="openForm()">新增类型</el-button>
    <el-table :data="list" border stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="名称" />
      <el-table-column prop="sort_order" label="排序" width="100" />
      <el-table-column label="操作" width="180">
        <template #default="{ row }">
          <el-button size="small" @click="openForm(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="del(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-dialog v-model="dialogVisible" :title="formData.id ? '编辑类型' : '新增类型'" width="400">
      <el-form :model="formData" label-width="80px">
        <el-form-item label="名称"><el-input v-model="formData.name" /></el-form-item>
        <el-form-item label="排序"><el-input-number v-model="formData.sort_order" :min="0" /></el-form-item>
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
import { courseTypes } from '../api/index.js'

const list = ref([])
const dialogVisible = ref(false)
const formData = reactive({ id: null, name: '', sort_order: 0 })

async function load() {
  const { data } = await courseTypes.list()
  list.value = data.results || data
}

function openForm(row) {
  if (row) {
    formData.id = row.id
    formData.name = row.name
    formData.sort_order = row.sort_order
  } else {
    formData.id = null
    formData.name = ''
    formData.sort_order = 0
  }
  dialogVisible.value = true
}

async function save() {
  if (!formData.name) { ElMessage.warning('名称必填'); return }
  try {
    if (formData.id) {
      await courseTypes.update(formData.id, { name: formData.name, sort_order: formData.sort_order })
    } else {
      await courseTypes.create(formData)
    }
    ElMessage.success('保存成功')
    dialogVisible.value = false
    load()
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || '保存失败')
  }
}

async function del(id) {
  await ElMessageBox.confirm('确定删除该类型？')
  await courseTypes.delete(id)
  ElMessage.success('已删除')
  load()
}

onMounted(load)
</script>

<style scoped>
.mb-3 { margin-bottom: 16px; }
</style>
