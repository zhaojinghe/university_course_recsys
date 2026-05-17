from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from server.admin_auth import IsAdminUser
from rest_framework.permissions import IsAuthenticated
from .models import DbCourseReview


class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


@api_view(["GET", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def review_list(request):
    if request.method == "GET":
        keyword = request.GET.get("keyword", "").strip()
        course_id = request.GET.get("course_id")
        qs = DbCourseReview.objects.select_related("user", "course").all().order_by("-create_time")
        if keyword:
            qs = qs.filter(content__icontains=keyword)
        if course_id:
            qs = qs.filter(course_id=course_id)
        paginator = StandardPagination()
        page = paginator.paginate_queryset(qs, request)
        data = [{"id": r.id, "user_id": r.user_id, "username": r.user.username, "course_id": r.course_id, "course_name": r.course.name, "rating": r.rating, "content": r.content, "create_time": r.create_time.isoformat()} for r in page]
        return paginator.get_paginated_response(data)
    return Response({"detail": "Method not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)


@api_view(["GET", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def review_detail(request, pk):
    try:
        r = DbCourseReview.objects.get(pk=pk)
    except DbCourseReview.DoesNotExist:
        return Response({"detail": "不存在"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        return Response({"id": r.id, "user_id": r.user_id, "course_id": r.course_id, "rating": r.rating, "content": r.content, "create_time": r.create_time.isoformat()})
    r.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
