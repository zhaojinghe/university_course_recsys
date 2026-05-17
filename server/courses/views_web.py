from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_GET
from django.core.paginator import Paginator
from .models import DbCourse, DbCourseType


@require_GET
def index(request):
    """首页：展示课程统计与入口"""
    total_courses = DbCourse.objects.count()
    total_types = DbCourseType.objects.count()
    return render(
        request,
        "course/index.html",
        {"total_courses": total_courses, "total_types": total_types},
    )


@require_GET
def course_list(request):
    """课程列表，分页+搜索"""
    keyword = (request.GET.get("keyword") or "").strip()
    type_id = request.GET.get("type_id")
    qs = DbCourse.objects.select_related("type").all().order_by("-id")
    if keyword:
        qs = qs.filter(name__icontains=keyword)
    if type_id:
        qs = qs.filter(type_id=type_id)
    paginator = Paginator(qs, 12)
    page_num = request.GET.get("page", 1)
    page = paginator.get_page(page_num)
    types = DbCourseType.objects.all().order_by("sort_order")
    return render(
        request,
        "course/list.html",
        {"page": page, "types": types, "keyword": keyword, "type_id": type_id},
    )


@require_GET
def course_detail(request, pk):
    """课程详情"""
    course = get_object_or_404(DbCourse.objects.select_related("type"), pk=pk)
    return render(request, "course/detail.html", {"course": course})


@require_GET
def search(request):
    """智能搜索页（可复用 list 或独立）"""
    return course_list(request)
