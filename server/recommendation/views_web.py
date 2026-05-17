from django.shortcuts import render
from django.views.decorators.http import require_GET
from django.core.paginator import Paginator
from courses.models import DbCourse


@require_GET
def recommend_page(request):
    """推荐课程页：调用协同过滤，未登录则展示热门课程"""
    from .item_cf import get_recommendations_for_user

    user_id = request.session.get("site_user_id")
    if user_id:
        course_ids = get_recommendations_for_user(user_id, top_n=12)
        courses = list(DbCourse.objects.filter(id__in=course_ids).select_related("type"))
        # 保持推荐顺序
        order = {cid: i for i, cid in enumerate(course_ids)}
        courses.sort(key=lambda c: order.get(c.id, 999))
    else:
        courses = list(
            DbCourse.objects.select_related("type").all().order_by("-id")[:12]
        )
    return render(request, "recommend/recommend.html", {"courses": courses})
