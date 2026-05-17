from django.shortcuts import render
from django.views.decorators.http import require_GET
from .models import DbCourseReview


@require_GET
def review_list(request, course_id):
    """课程评价列表（在课程详情页内展示，此视图可选）"""
    reviews = DbCourseReview.objects.filter(course_id=course_id).select_related("user").order_by("-create_time")[:20]
    return render(request, "reviews/list.html", {"reviews": reviews, "course_id": course_id})
