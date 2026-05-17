from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from server.admin_auth import IsAdminUser
from rest_framework.permissions import IsAuthenticated
from .models import DbPost, DbReply


class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


@api_view(["GET", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def post_list(request):
    if request.method == "GET":
        keyword = request.GET.get("keyword", "").strip()
        qs = DbPost.objects.select_related("user").all().order_by("-create_time")
        if keyword:
            qs = qs.filter(title__icontains=keyword) | qs.filter(content__icontains=keyword)
        paginator = StandardPagination()
        page = paginator.paginate_queryset(qs, request)
        data = [{"id": p.id, "user_id": p.user_id, "username": p.user.username, "title": p.title, "content": (p.content or "")[:200], "create_time": p.create_time.isoformat()} for p in page]
        return paginator.get_paginated_response(data)
    return Response({"detail": "Method not allowed"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)


@api_view(["GET", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def post_detail(request, pk):
    try:
        p = DbPost.objects.select_related("user").get(pk=pk)
    except DbPost.DoesNotExist:
        return Response({"detail": "不存在"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        replies = DbReply.objects.filter(post_id=pk).select_related("user").order_by("create_time")
        reply_data = [{"id": r.id, "user_id": r.user_id, "username": r.user.username, "content": r.content, "create_time": r.create_time.isoformat()} for r in replies]
        return Response({"id": p.id, "title": p.title, "content": p.content, "username": p.user.username, "create_time": p.create_time.isoformat(), "replies": reply_data})
    p.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(["GET", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def reply_list(request):
    post_id = request.GET.get("post_id")
    if not post_id:
        return Response({"detail": "post_id required"}, status=status.HTTP_400_BAD_REQUEST)
    qs = DbReply.objects.filter(post_id=post_id).select_related("user").order_by("create_time")
    data = [{"id": r.id, "post_id": r.post_id, "user_id": r.user_id, "username": r.user.username, "content": r.content, "create_time": r.create_time.isoformat()} for r in qs]
    return Response({"results": data})


@api_view(["DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def reply_detail(request, pk):
    try:
        r = DbReply.objects.get(pk=pk)
    except DbReply.DoesNotExist:
        return Response({"detail": "不存在"}, status=status.HTTP_404_NOT_FOUND)
    r.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
