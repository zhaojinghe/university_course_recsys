from django.contrib.auth import authenticate, login, logout
from django.views.decorators.http import require_POST, require_GET
from django.views.decorators.csrf import csrf_exempt
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from server.admin_auth import IsAdminUser
from .models import DbUser


class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


@csrf_exempt
@api_view(["POST"])
@permission_classes([AllowAny])
def admin_login(request):
    username = request.data.get("username") or ""
    password = request.data.get("password") or ""
    user = authenticate(request, username=username, password=password)
    if user and user.is_staff:
        login(request, user)
        return Response({"success": True, "username": user.username})
    return Response({"success": False, "detail": "用户名或密码错误或非管理员"}, status=status.HTTP_401_UNAUTHORIZED)


@api_view(["POST"])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_logout(request):
    logout(request)
    return Response({"success": True})


@api_view(["GET"])
@permission_classes([IsAuthenticated, IsAdminUser])
def admin_whoami(request):
    return Response({"username": request.user.username, "id": request.user.id})


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated, IsAdminUser])
def user_list(request):
    if request.method == "GET":
        keyword = request.GET.get("keyword", "").strip()
        qs = DbUser.objects.all().order_by("-id")
        if keyword:
            qs = qs.filter(username__icontains=keyword) | qs.filter(real_name__icontains=keyword)
        paginator = StandardPagination()
        page = paginator.paginate_queryset(qs, request)
        data = [
            {"id": u.id, "username": u.username, "real_name": u.real_name, "major": u.major, "email": u.email, "phone": u.phone, "create_time": u.create_time.isoformat()}
            for u in page
        ]
        return paginator.get_paginated_response(data)
    else:
        username = (request.data.get("username") or "").strip()
        password = request.data.get("password") or ""
        real_name = (request.data.get("real_name") or "").strip()
        major = (request.data.get("major") or "").strip()
        email = (request.data.get("email") or "").strip()
        phone = (request.data.get("phone") or "").strip()
        if not username or not password:
            return Response({"detail": "用户名和密码必填"}, status=status.HTTP_400_BAD_REQUEST)
        if DbUser.objects.filter(username=username).exists():
            return Response({"detail": "用户名已存在"}, status=status.HTTP_400_BAD_REQUEST)
        import hashlib
        DbUser.objects.create(username=username, password=hashlib.md5(password.encode()).hexdigest(), real_name=real_name or None, major=major or None, email=email or None, phone=phone or None)
        return Response({"success": True}, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def user_detail(request, pk):
    try:
        u = DbUser.objects.get(pk=pk)
    except DbUser.DoesNotExist:
        return Response({"detail": "不存在"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        return Response({"id": u.id, "username": u.username, "real_name": u.real_name, "major": u.major, "email": u.email, "phone": u.phone})
    elif request.method == "PUT":
        u.real_name = (request.data.get("real_name") or "").strip() or u.real_name
        u.major = (request.data.get("major") or "").strip() or u.major
        u.email = (request.data.get("email") or "").strip() or u.email
        u.phone = (request.data.get("phone") or "").strip() or u.phone
        if request.data.get("password"):
            import hashlib
            u.password = hashlib.md5(request.data.get("password").encode()).hexdigest()
        u.save()
        return Response({"success": True})
    else:
        u.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
