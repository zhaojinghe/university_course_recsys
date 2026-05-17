from django.shortcuts import render, redirect
from django.views.decorators.http import require_GET
from django.contrib import messages
from .models import DbLearningRecord


@require_GET
def progress_list(request):
    """个人学习进度（需登录）"""
    user_id = request.session.get("site_user_id")
    if not user_id:
        messages.error(request, "请先登录")
        return redirect("users:login")
    records = DbLearningRecord.objects.filter(user_id=user_id).select_related(
        "course", "course__type"
    ).order_by("-update_time")
    return render(request, "progress/list.html", {"records": records})
