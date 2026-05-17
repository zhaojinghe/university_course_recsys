from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from server.admin_auth import IsAdminUser
from rest_framework.permissions import IsAuthenticated
from .models import DbCourse, DbCourseType


class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated, IsAdminUser])
def course_type_list(request):
    if request.method == "GET":
        qs = DbCourseType.objects.all().order_by("sort_order", "id")
        data = [{"id": t.id, "name": t.name, "sort_order": t.sort_order} for t in qs]
        return Response({"results": data, "count": len(data)})
    else:
        name = (request.data.get("name") or "").strip()
        sort_order = request.data.get("sort_order", 0)
        if not name:
            return Response({"detail": "名称必填"}, status=status.HTTP_400_BAD_REQUEST)
        t = DbCourseType.objects.create(name=name, sort_order=sort_order)
        return Response({"id": t.id, "success": True}, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def course_type_detail(request, pk):
    try:
        t = DbCourseType.objects.get(pk=pk)
    except DbCourseType.DoesNotExist:
        return Response({"detail": "不存在"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        return Response({"id": t.id, "name": t.name, "sort_order": t.sort_order})
    elif request.method == "PUT":
        t.name = (request.data.get("name") or "").strip() or t.name
        if "sort_order" in request.data:
            t.sort_order = request.data["sort_order"]
        t.save()
        return Response({"success": True})
    else:
        t.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated, IsAdminUser])
def course_list(request):
    if request.method == "GET":
        keyword = request.GET.get("keyword", "").strip()
        type_id = request.GET.get("type_id")
        qs = DbCourse.objects.select_related("type").all().order_by("-id")
        if keyword:
            qs = qs.filter(name__icontains=keyword)
        if type_id:
            qs = qs.filter(type_id=type_id)
        paginator = StandardPagination()
        page = paginator.paginate_queryset(qs, request)
        data = [
            {"id": c.id, "name": c.name, "type_id": c.type_id, "type_name": c.type.name, "cover": c.cover, "description": c.description, "teacher": c.teacher, "credit": str(c.credit) if c.credit else None, "duration_hours": c.duration_hours}
            for c in page
        ]
        return paginator.get_paginated_response(data)
    else:
        name = (request.data.get("name") or "").strip()
        type_id = request.data.get("type_id")
        cover = request.data.get("cover", "").strip()
        description = request.data.get("description", "").strip()
        teacher = (request.data.get("teacher") or "").strip()
        credit = request.data.get("credit")
        duration_hours = request.data.get("duration_hours")
        if not name or not type_id:
            return Response({"detail": "课程名称和类型必填"}, status=status.HTTP_400_BAD_REQUEST)
        c = DbCourse.objects.create(name=name, type_id=type_id, cover=cover or None, description=description or None, teacher=teacher or None, credit=credit, duration_hours=duration_hours)
        return Response({"id": c.id, "success": True}, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def course_detail(request, pk):
    try:
        c = DbCourse.objects.select_related("type").get(pk=pk)
    except DbCourse.DoesNotExist:
        return Response({"detail": "不存在"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        return Response({"id": c.id, "name": c.name, "type_id": c.type_id, "type_name": c.type.name, "cover": c.cover, "description": c.description, "teacher": c.teacher, "credit": str(c.credit) if c.credit else None, "duration_hours": c.duration_hours})
    elif request.method == "PUT":
        c.name = (request.data.get("name") or "").strip() or c.name
        if request.data.get("type_id") is not None:
            c.type_id = request.data["type_id"]
        if "cover" in request.data:
            c.cover = request.data["cover"] or None
        if "description" in request.data:
            c.description = request.data["description"] or None
        if "teacher" in request.data:
            c.teacher = request.data["teacher"] or None
        if "credit" in request.data:
            c.credit = request.data["credit"]
        if "duration_hours" in request.data:
            c.duration_hours = request.data["duration_hours"]
        c.save()
        return Response({"success": True})
    else:
        c.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
