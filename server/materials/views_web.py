from django.shortcuts import render
from django.views.decorators.http import require_GET
from django.core.paginator import Paginator
from .models import DbMaterial


@require_GET
def material_list(request):
    """学习资料列表，分页+搜索"""
    keyword = (request.GET.get("keyword") or "").strip()
    course_id = request.GET.get("course_id")
    qs = DbMaterial.objects.select_related("course").all().order_by("-id")
    if keyword:
        qs = qs.filter(title__icontains=keyword)
    if course_id:
        qs = qs.filter(course_id=course_id)
    paginator = Paginator(qs, 12)
    page = paginator.get_page(request.GET.get("page", 1))
    return render(request, "materials/list.html", {"page": page, "keyword": keyword, "course_id": course_id})
