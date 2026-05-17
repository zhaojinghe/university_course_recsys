<template>
  <div>
    <el-button type="primary" class="mb-3" @click="openForm()">新增配置</el-button>
    <el-table :data="list" border stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="config_key" label="Key" width="160" />
      <el-table-column prop="config_value" label="Value" show-overflow-tooltip />
      <el-table-column prop="remark" label="备注" width="140" />
      <el-table-column label="操作" width="180">
        <template #default="{ row }">
          <el-button size="small" @click="openForm(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="del(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-dialog v-model="dialogVisible" :title="formData.id ? '编辑配置' : '新增配置'" width="450">
      <el-form :model="formData" label-width="90px">
        <el-form-item label="Key"><el-input v-model="formData.config_key" :disabled="!!formData.id" /></el-form-item>
        <el-form-item label="Value"><el-input v-model="formData.config_value" type="textarea" rows="2" /></el-form-item>
        <el-form-item label="备注"><el-input v-model="formData.remark" /></el-form-item>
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
import { configs } from '../api/index.js'

const list = ref([])
const dialogVisible = ref(false)
const formData = reactive({ id: null, config_key: '', config_value: '', remark: '' })

async function load() {
  const { data } = await configs.list()
  list.value = data.results || data
}

function openForm(row) {
  if (row) {
    formData.id = row.id
    formData.config_key = row.config_key
    formData.config_value = row.config_value || ''
    formData.remark = row.remark || ''
  } else {
    formData.id = null
    formData.config_key = formData.config_value = formData.remark = ''
  }
  dialogVisible.value = true
}

async function save() {
  if (!formData.config_key) { ElMessage.warning('Key必填'); return }
  try {
    if (formData.id) {
      await configs.update(formData.id, { config_value: formData.config_value, remark: formData.remark })
    } else {
      await configs.create(formData)
    }
    ElMessage.success('保存成功')
    dialogVisible.value = false
    load()
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || '保存失败')
  }
}

async function del(id) {
  await ElMessageBox.confirm('确定删除该配置？')
  await configs.delete(id)
  ElMessage.success('已删除')
  load()
}

onMounted(load)
</script>

<style scoped>
.mb-3 { margin-bottom: 16px; }
</style>
