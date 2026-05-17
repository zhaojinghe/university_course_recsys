<template>
  <div>
    <h3 class="page-title">数据概览</h3>
    <el-row :gutter="16" class="stats-row">
      <el-col :span="6"><el-card shadow="hover"><div class="stat-num">{{ stats.user_count }}</div><div class="stat-label">用户总数</div></el-card></el-col>
      <el-col :span="6"><el-card shadow="hover"><div class="stat-num">{{ stats.course_count }}</div><div class="stat-label">课程总数</div></el-card></el-col>
      <el-col :span="6"><el-card shadow="hover"><div class="stat-num">{{ stats.progress_count }}</div><div class="stat-label">学习记录数</div></el-card></el-col>
      <el-col :span="6"><el-card shadow="hover"><div class="stat-num">{{ stats.study_minutes }}</div><div class="stat-label">学习总时长(分钟)</div></el-card></el-col>
    </el-row>
    <el-row :gutter="16">
      <el-col :span="12"><el-card><div ref="chart1" class="chart"></div></el-card></el-col>
      <el-col :span="12"><el-card><div ref="chart2" class="chart"></div></el-card></el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import * as echarts from 'echarts'
import { dashboard } from '../api/index.js'

const stats = ref({
  user_count: 0,
  course_count: 0,
  type_count: 0,
  progress_count: 0,
  study_minutes: 0,
  post_count: 0,
  exam_record_count: 0,
})

const chart1 = ref(null)
const chart2 = ref(null)

onMounted(async () => {
  const { data } = await dashboard.stats()
  stats.value = data

  if (chart1.value) {
    const ch = echarts.init(chart1.value)
    ch.setOption({
      title: { text: '数据统计' },
      tooltip: {},
      xAxis: { type: 'category', data: ['用户', '课程', '学习记录', '帖子', '考试记录'] },
      yAxis: { type: 'value' },
      series: [{ data: [data.user_count, data.course_count, data.progress_count, data.post_count, data.exam_record_count], type: 'bar' }],
    })
  }
  if (chart2.value) {
    const ch = echarts.init(chart2.value)
    ch.setOption({
      title: { text: '学习时长(分钟)' },
      tooltip: {},
      series: [{ type: 'pie', radius: '60%', data: [{ value: data.study_minutes, name: '学习时长' }, { value: Math.max(1, data.user_count * 10 - data.study_minutes), name: '其他' }] }],
    })
  }
})
</script>

<style scoped>
.page-title { margin-bottom: 20px; }
.stats-row { margin-bottom: 20px; }
.stat-num { font-size: 28px; color: #409eff; font-weight: bold; }
.stat-label { color: #909399; font-size: 14px; margin-top: 4px; }
.chart { height: 300px; }
</style>
