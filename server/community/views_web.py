from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_GET, require_POST
from django.core.paginator import Paginator
from django.contrib import messages
from django.shortcuts import redirect
from .models import DbPost, DbReply


@require_GET
def post_list(request):
    """帖子列表，分页+搜索"""
    keyword = (request.GET.get("keyword") or "").strip()
    qs = DbPost.objects.select_related("user").all().order_by("-create_time")
    if keyword:
        qs = qs.filter(title__icontains=keyword) | qs.filter(content__icontains=keyword)
    paginator = Paginator(qs, 15)
    page = paginator.get_page(request.GET.get("page", 1))
    return render(request, "community/list.html", {"page": page, "keyword": keyword})


@require_GET
def post_detail(request, pk):
    """帖子详情与回复"""
    post = get_object_or_404(DbPost.objects.select_related("user"), pk=pk)
    replies = DbReply.objects.filter(post_id=pk).select_related("user").order_by("create_time")
    return render(request, "community/detail.html", {"post": post, "replies": replies})


@require_POST
def reply_submit(request, post_id):
    """提交回复（需登录）"""
    if not request.session.get("site_user_id"):
        messages.error(request, "请先登录")
        return redirect("community:detail", pk=post_id)
    content = (request.POST.get("content") or "").strip()
    if not content:
        messages.error(request, "回复内容不能为空")
        return redirect("community:detail", pk=post_id)
    DbReply.objects.create(post_id=post_id, user_id=request.session["site_user_id"], content=content)
    messages.success(request, "回复成功")
    return redirect("community:detail", pk=post_id)
