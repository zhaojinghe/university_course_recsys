from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from server.admin_auth import IsAdminUser
from rest_framework.permissions import IsAuthenticated
from .models import DbLearningRecord


class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


@api_view(["GET"])
@permission_classes([IsAuthenticated, IsAdminUser])
def progress_list(request):
    keyword = request.GET.get("keyword", "").strip()
    user_id = request.GET.get("user_id")
    course_id = request.GET.get("course_id")
    qs = DbLearningRecord.objects.select_related("user", "course", "course__type").all().order_by("-update_time")
    if keyword:
        qs = qs.filter(user__username__icontains=keyword) | qs.filter(course__name__icontains=keyword)
    if user_id:
        qs = qs.filter(user_id=user_id)
    if course_id:
        qs = qs.filter(course_id=course_id)
    paginator = StandardPagination()
    page = paginator.paginate_queryset(qs, request)
    data = [
        {"id": r.id, "user_id": r.user_id, "username": r.user.username, "course_id": r.course_id, "course_name": r.course.name, "progress_percent": r.progress_percent, "study_minutes": r.study_minutes, "last_study_time": r.last_study_time.isoformat() if r.last_study_time else None}
        for r in page
    ]
    return paginator.get_paginated_response(data)
