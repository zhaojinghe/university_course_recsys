import hashlib
from django.shortcuts import render, redirect
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from .models import DbUser


def _md5(s):
    return hashlib.md5(s.encode()).hexdigest()


@require_GET
def login_page(request):
    if request.session.get("site_user_id"):
        return redirect("courses:index")
    return render(request, "user/login.html")


@require_POST
def login_submit(request):
    username = (request.POST.get("username") or "").strip()
    password = request.POST.get("password") or ""
    if not username or not password:
        messages.error(request, "请输入用户名和密码")
        return redirect("users:login")
    try:
        user = DbUser.objects.get(username=username)
    except DbUser.DoesNotExist:
        messages.error(request, "用户名或密码错误")
        return redirect("users:login")
    if user.password != _md5(password):
        messages.error(request, "用户名或密码错误")
        return redirect("users:login")
    request.session["site_user_id"] = user.id
    request.session["site_username"] = user.username
    next_url = request.GET.get("next") or "courses:index"
    return redirect(next_url)


@require_GET
def logout_view(request):
    request.session.flush()
    return redirect("courses:index")


@require_GET
def register_page(request):
    if request.session.get("site_user_id"):
        return redirect("courses:index")
    return render(request, "user/register.html")


@require_POST
def register_submit(request):
    username = (request.POST.get("username") or "").strip()
    password = request.POST.get("password") or ""
    real_name = (request.POST.get("real_name") or "").strip()
    major = (request.POST.get("major") or "").strip()
    email = (request.POST.get("email") or "").strip()
    phone = (request.POST.get("phone") or "").strip()
    if not username or not password:
        messages.error(request, "用户名和密码不能为空")
        return redirect("users:register")
    if DbUser.objects.filter(username=username).exists():
        messages.error(request, "用户名已存在")
        return redirect("users:register")
    DbUser.objects.create(
        username=username,
        password=_md5(password),
        real_name=real_name or None,
        major=major or None,
        email=email or None,
        phone=phone or None,
    )
    messages.success(request, "注册成功，请登录")
    return redirect("users:login")


@require_GET
def center(request):
    if not request.session.get("site_user_id"):
        messages.error(request, "请先登录")
        return redirect("users:login")
    try:
        user = DbUser.objects.get(id=request.session["site_user_id"])
    except DbUser.DoesNotExist:
        request.session.flush()
        return redirect("users:login")
    return render(request, "user/center.html", {"user": user})
