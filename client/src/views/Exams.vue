<template>
  <div>
    <el-form inline class="mb-3">
      <el-input v-model="keyword" placeholder="考试标题" clearable style="width:160px" @keyup.enter="load" />
      <el-button type="primary" @click="load">搜索</el-button>
      <el-button @click="openForm()">新增考试</el-button>
      <el-button @click="showRecords = true">考试记录</el-button>
    </el-form>
    <el-table :data="list" border stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="title" label="标题" />
      <el-table-column prop="course_name" label="关联课程" width="120" />
      <el-table-column prop="total_score" label="总分" width="80" />
      <el-table-column prop="duration_minutes" label="时长(分)" width="100" />
      <el-table-column label="操作" width="220">
        <template #default="{ row }">
          <el-button size="small" @click="openForm(row)">编辑</el-button>
          <el-button size="small" @click="openQuestions(row)">题目</el-button>
          <el-button size="small" type="danger" @click="del(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-pagination v-model:current-page="page" :page-size="10" :total="total" layout="total, prev, pager, next" @current-change="load" class="mt-3" />
    <el-dialog v-model="dialogVisible" :title="formData.id ? '编辑考试' : '新增考试'" width="450">
      <el-form :model="formData" label-width="100px">
        <el-form-item label="标题"><el-input v-model="formData.title" /></el-form-item>
        <el-form-item label="关联课程"><el-select v-model="formData.course_id" placeholder="可选" clearable style="width:100%"><el-option v-for="c in courses" :key="c.id" :label="c.name" :value="c.id" /></el-select></el-form-item>
        <el-form-item label="总分"><el-input-number v-model="formData.total_score" :min="1" /></el-form-item>
        <el-form-item label="时长(分钟)"><el-input-number v-model="formData.duration_minutes" :min="1" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>
    <el-dialog v-model="questionsVisible" title="题目管理" width="700">
      <el-button size="small" class="mb-2" @click="openQuestionForm()">新增题目</el-button>
      <el-table :data="questions" border size="small">
        <el-table-column prop="content" label="题目" show-overflow-tooltip />
        <el-table-column prop="question_type" label="类型" width="80" />
        <el-table-column prop="score" label="分值" width="70" />
        <el-table-column label="操作" width="120">
          <template #default="{ row }">
            <el-button size="small" type="primary" link @click="openQuestionForm(row)">编辑</el-button>
            <el-button size="small" type="danger" link @click="delQuestion(row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <el-dialog v-model="questionFormVisible" :title="questionForm.id ? '编辑题目' : '新增题目'" width="500" append-to-body>
        <el-form :model="questionForm" label-width="90px">
          <el-form-item label="类型"><el-select v-model="questionForm.question_type"><el-option label="选择题" value="choice" /><el-option label="判断题" value="judge" /></el-select></el-form-item>
          <el-form-item label="题目"><el-input v-model="questionForm.content" type="textarea" rows="2" /></el-form-item>
          <el-form-item v-if="questionForm.question_type==='choice'" label="选项JSON"><el-input v-model="questionForm.options_json" placeholder='["A","B","C","D"]' /></el-form-item>
          <el-form-item label="答案"><el-input v-model="questionForm.answer" /></el-form-item>
          <el-form-item label="分值"><el-input-number v-model="questionForm.score" :min="1" /></el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="questionFormVisible = false">取消</el-button>
          <el-button type="primary" @click="saveQuestion">保存</el-button>
        </template>
      </el-dialog>
    </el-dialog>
    <el-dialog v-model="showRecords" title="考试记录" width="700">
      <el-table :data="records" border>
        <el-table-column prop="exam_title" label="考试" />
        <el-table-column prop="username" label="用户" width="100" />
        <el-table-column prop="score" label="得分" width="80" />
        <el-table-column prop="submit_time" label="提交时间" width="180" />
      </el-table>
      <el-pagination v-model:current-page="recordPage" :page-size="10" :total="recordTotal" layout="total, prev, pager, next" @current-change="loadRecords" class="mt-2" />
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { exams, courses as coursesApi } from '../api/index.js'

const keyword = ref('')
const page = ref(1)
const total = ref(0)
const list = ref([])
const courses = ref([])
const dialogVisible = ref(false)
const formData = reactive({ id: null, title: '', course_id: null, total_score: 100, duration_minutes: 60 })

const questionsVisible = ref(false)
const currentExamId = ref(null)
const questions = ref([])
const questionFormVisible = ref(false)
const questionForm = reactive({ id: null, question_type: 'choice', content: '', options_json: '', answer: '', score: 10 })

const showRecords = ref(false)
const records = ref([])
const recordPage = ref(1)
const recordTotal = ref(0)

async function load() {
  const { data } = await exams.list({ keyword: keyword.value, page: page.value })
  list.value = data.results
  total.value = data.count
}

async function loadCourses() {
  const { data } = await coursesApi.list({ page_size: 200 })
  courses.value = data.results || []
}

function openForm(row) {
  if (row) {
    formData.id = row.id
    formData.title = row.title
    formData.course_id = row.course_id
    formData.total_score = row.total_score
    formData.duration_minutes = row.duration_minutes
  } else {
    formData.id = null
    formData.title = ''
    formData.course_id = null
    formData.total_score = 100
    formData.duration_minutes = 60
  }
  dialogVisible.value = true
}

async function save() {
  if (!formData.title) { ElMessage.warning('标题必填'); return }
  try {
    if (formData.id) await exams.update(formData.id, formData)
    else await exams.create(formData)
    ElMessage.success('保存成功')
    dialogVisible.value = false
    load()
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || '保存失败')
  }
}

async function del(id) {
  await ElMessageBox.confirm('确定删除该考试？')
  await exams.delete(id)
  ElMessage.success('已删除')
  load()
}

async function openQuestions(row) {
  currentExamId.value = row.id
  const { data } = await exams.questions(row.id)
  questions.value = data.results || data
  questionsVisible.value = true
}

function openQuestionForm(q) {
  if (q) {
    questionForm.id = q.id
    questionForm.question_type = q.question_type
    questionForm.content = q.content
    questionForm.options_json = q.options_json || ''
    questionForm.answer = q.answer
    questionForm.score = q.score
  } else {
    questionForm.id = null
    questionForm.question_type = 'choice'
    questionForm.content = questionForm.options_json = questionForm.answer = ''
    questionForm.score = 10
  }
  questionFormVisible.value = true
}

async function saveQuestion() {
  if (!questionForm.content || !questionForm.answer) { ElMessage.warning('题目和答案必填'); return }
  try {
    const payload = { question_type: questionForm.question_type, content: questionForm.content, options_json: questionForm.options_json || null, answer: questionForm.answer, score: questionForm.score }
    if (questionForm.id) await exams.updateQuestion(currentExamId.value, questionForm.id, payload)
    else await exams.createQuestion(currentExamId.value, payload)
    ElMessage.success('保存成功')
    questionFormVisible.value = false
    const { data } = await exams.questions(currentExamId.value)
    questions.value = data.results || data
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || '保存失败')
  }
}

async function delQuestion(qId) {
  await ElMessageBox.confirm('确定删除该题目？')
  await exams.deleteQuestion(currentExamId.value, qId)
  ElMessage.success('已删除')
  const { data } = await exams.questions(currentExamId.value)
  questions.value = data.results || data
}

async function loadRecords() {
  const { data } = await exams.records({ page: recordPage.value })
  records.value = data.results
  recordTotal.value = data.count
}

onMounted(() => { load(); loadCourses() })
</script>

<style scoped>
.mb-3 { margin-bottom: 16px; }
.mt-3 { margin-top: 16px; }
.mb-2 { margin-bottom: 8px; }
.mt-2 { margin-top: 8px; }
</style>
