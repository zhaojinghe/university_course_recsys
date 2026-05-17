<template>
  <div>
    <el-form inline class="mb-3">
      <el-input v-model="keyword" placeholder="课程名称" clearable style="width:160px" />
      <el-select v-model="typeId" placeholder="类型" clearable style="width:120px">
        <el-option v-for="t in types" :key="t.id" :label="t.name" :value="t.id" />
      </el-select>
      <el-button type="primary" @click="load">搜索</el-button>
      <el-button @click="openForm()">新增课程</el-button>
    </el-form>
    <el-table :data="list" border stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="课程名" />
      <el-table-column prop="type_name" label="类型" width="100" />
      <el-table-column prop="teacher" label="教师" width="100" />
      <el-table-column prop="credit" label="学分" width="80" />
      <el-table-column prop="duration_hours" label="学时" width="80" />
      <el-table-column label="操作" width="180">
        <template #default="{ row }">
          <el-button size="small" @click="openForm(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="del(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="total, prev, pager, next" @current-change="load" class="mt-3" />
    <el-dialog v-model="dialogVisible" :title="formData.id ? '编辑课程' : '新增课程'" width="520">
      <el-form :model="formData" label-width="90px">
        <el-form-item label="课程名"><el-input v-model="formData.name" /></el-form-item>
        <el-form-item label="类型"><el-select v-model="formData.type_id" placeholder="请选择" style="width:100%"><el-option v-for="t in types" :key="t.id" :label="t.name" :value="t.id" /></el-select></el-form-item>
        <el-form-item label="封面">
          <el-input v-model="formData.cover" placeholder="图片URL或上传" class="mr-2" />
          <el-upload :show-file-list="false" :http-request="handleCoverUpload" accept="image/*">
            <el-button size="small" type="primary">上传图片</el-button>
          </el-upload>
          <div v-if="formData.cover" class="mt-2"><img :src="formData.cover.startsWith('http')||formData.cover.startsWith('/') ? formData.cover : ('http://127.0.0.1:8000'+formData.cover)" alt="封面预览" style="max-width:200px;max-height:120px;object-fit:contain" /></div>
        </el-form-item>
        <el-form-item label="简介"><el-input v-model="formData.description" type="textarea" rows="2" /></el-form-item>
        <el-form-item label="教师"><el-input v-model="formData.teacher" /></el-form-item>
        <el-form-item label="学分"><el-input-number v-model="formData.credit" :min="0" :precision="1" /></el-form-item>
        <el-form-item label="学时"><el-input-number v-model="formData.duration_hours" :min="0" /></el-form-item>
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
import { courses, courseTypes, upload } from '../api/index.js'

const keyword = ref('')
const typeId = ref('')
const page = ref(1)
const total = ref(0)
const list = ref([])
const types = ref([])
const dialogVisible = ref(false)
const formData = reactive({ id: null, name: '', type_id: null, cover: '', description: '', teacher: '', credit: null, duration_hours: null })

async function load() {
  const { data } = await courses.list({ keyword: keyword.value, type_id: typeId.value, page: page.value })
  list.value = data.results
  total.value = data.count
}

async function loadTypes() {
  const { data } = await courseTypes.list()
  types.value = data.results || data
}

function openForm(row) {
  if (row) {
    formData.id = row.id
    formData.name = row.name
    formData.type_id = row.type_id
    formData.cover = row.cover || ''
    formData.description = row.description || ''
    formData.teacher = row.teacher || ''
    formData.credit = row.credit != null ? Number(row.credit) : null
    formData.duration_hours = row.duration_hours
  } else {
    formData.id = null
    formData.name = formData.cover = formData.description = formData.teacher = ''
    formData.type_id = types.value[0]?.id || null
    formData.credit = formData.duration_hours = null
  }
  dialogVisible.value = true
}

async function save() {
  if (!formData.name || !formData.type_id) { ElMessage.warning('课程名和类型必填'); return }
  try {
    const payload = { name: formData.name, type_id: formData.type_id, cover: formData.cover, description: formData.description, teacher: formData.teacher, credit: formData.credit, duration_hours: formData.duration_hours }
    if (formData.id) {
      await courses.update(formData.id, payload)
    } else {
      await courses.create(payload)
    }
    ElMessage.success('保存成功')
    dialogVisible.value = false
    load()
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || '保存失败')
  }
}

async function del(id) {
  await ElMessageBox.confirm('确定删除该课程？')
  await courses.delete(id)
  ElMessage.success('已删除')
  load()
}

async function handleCoverUpload({ file }) {
  try {
    const { data } = await upload.image(file)
    formData.cover = data.url
    ElMessage.success('上传成功')
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || '上传失败')
  }
}

onMounted(() => { loadTypes(); load() })
</script>

<style scoped>
.mb-3 { margin-bottom: 16px; }
.mt-3 { margin-top: 16px; }
.mr-2 { margin-right: 8px; }
.mt-2 { margin-top: 8px; }
</style>
