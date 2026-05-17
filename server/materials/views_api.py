from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from server.admin_auth import IsAdminUser
from rest_framework.permissions import IsAuthenticated
from .models import DbMaterial


class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated, IsAdminUser])
def material_list(request):
    if request.method == "GET":
        keyword = request.GET.get("keyword", "").strip()
        course_id = request.GET.get("course_id")
        qs = DbMaterial.objects.select_related("course").all().order_by("-id")
        if keyword:
            qs = qs.filter(title__icontains=keyword)
        if course_id:
            qs = qs.filter(course_id=course_id)
        paginator = StandardPagination()
        page = paginator.paginate_queryset(qs, request)
        data = [{"id": m.id, "course_id": m.course_id, "course_name": m.course.name, "title": m.title, "file_path": m.file_path, "file_type": m.file_type, "size_kb": m.size_kb} for m in page]
        return paginator.get_paginated_response(data)
    else:
        course_id = request.data.get("course_id")
        title = (request.data.get("title") or "").strip()
        file_path = (request.data.get("file_path") or "").strip()
        file_type = (request.data.get("file_type") or "").strip()
        size_kb = request.data.get("size_kb")
        if not course_id or not title or not file_path:
            return Response({"detail": "课程、标题、文件路径必填"}, status=status.HTTP_400_BAD_REQUEST)
        m = DbMaterial.objects.create(course_id=course_id, title=title, file_path=file_path, file_type=file_type or None, size_kb=size_kb)
        return Response({"id": m.id, "success": True}, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def material_detail(request, pk):
    try:
        m = DbMaterial.objects.select_related("course").get(pk=pk)
    except DbMaterial.DoesNotExist:
        return Response({"detail": "不存在"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        return Response({"id": m.id, "course_id": m.course_id, "title": m.title, "file_path": m.file_path, "file_type": m.file_type, "size_kb": m.size_kb})
    elif request.method == "PUT":
        m.title = (request.data.get("title") or "").strip() or m.title
        if request.data.get("file_path") is not None:
            m.file_path = request.data["file_path"]
        if "file_type" in request.data:
            m.file_type = request.data["file_type"] or None
        if "size_kb" in request.data:
            m.size_kb = request.data["size_kb"]
        if "course_id" in request.data:
            m.course_id = request.data["course_id"]
        m.save()
        return Response({"success": True})
    else:
        m.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
