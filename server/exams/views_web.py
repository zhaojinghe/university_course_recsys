from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_GET, require_POST
from django.core.paginator import Paginator
from django.contrib import messages
from .models import DbExam, DbExamRecord, DbExamQuestion
import json


@require_GET
def exam_list(request):
    """考试列表"""
    qs = DbExam.objects.select_related("course").all().order_by("-id")
    paginator = Paginator(qs, 12)
    page = paginator.get_page(request.GET.get("page", 1))
    return render(request, "exam/list.html", {"page": page})


@require_GET
def exam_detail(request, pk):
    """考试详情/答题页"""
    exam = get_object_or_404(DbExam.objects.select_related("course"), pk=pk)
    questions = list(DbExamQuestion.objects.filter(exam_id=pk).order_by("sort_order", "id"))
    for q in questions:
        if q.options_json:
            try:
                q.options_list = json.loads(q.options_json)
            except Exception:
                q.options_list = []
        else:
            q.options_list = []
    return render(request, "exam/detail.html", {"exam": exam, "questions": questions})


@require_POST
def exam_submit(request, pk):
    """提交答卷"""
    user_id = request.session.get("site_user_id")
    if not user_id:
        messages.error(request, "请先登录")
        return redirect("exams:list")
    exam = get_object_or_404(DbExam, pk=pk)
    questions = list(DbExamQuestion.objects.filter(exam_id=pk).order_by("sort_order", "id"))
    answers = {}
    total_score = 0
    for q in questions:
        key = f"q_{q.id}"
        user_ans = (request.POST.get(key) or "").strip().lower()
        answers[str(q.id)] = user_ans
        if user_ans == (q.answer or "").strip().lower():
            total_score += q.score
    from django.utils import timezone
    record = DbExamRecord.objects.create(
        exam_id=pk,
        user_id=user_id,
        score=total_score,
        answers_json=json.dumps(answers, ensure_ascii=False),
        submit_time=timezone.now(),
    )
    messages.success(request, f"提交成功，得分：{total_score}")
    return redirect("exams:result", record_id=record.id)


@require_GET
def exam_result(request, record_id):
    """考试结果"""
    record = get_object_or_404(DbExamRecord.objects.select_related("exam", "user"), pk=record_id)
    if request.session.get("site_user_id") != record.user_id:
        messages.error(request, "无权查看")
        return redirect("exams:list")
    return render(request, "exam/result.html", {"record": record})
