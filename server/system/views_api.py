import os
import uuid
from django.conf import settings
from django.db.models import Sum
from rest_framework.decorators import api_view, permission_classes, parser_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
from server.admin_auth import IsAdminUser
from rest_framework.permissions import IsAuthenticated
from .models import DbSystemConfig
from users.models import DbUser
from courses.models import DbCourse, DbCourseType
from progress.models import DbLearningRecord
from community.models import DbPost
from exams.models import DbExamRecord


@api_view(["GET"])
@permission_classes([IsAuthenticated, IsAdminUser])
def dashboard(request):
    """仪表盘：参与人数、学习时长、课程数据等"""
    user_count = DbUser.objects.count()
    course_count = DbCourse.objects.count()
    type_count = DbCourseType.objects.count()
    progress_count = DbLearningRecord.objects.count()
    study_minutes = DbLearningRecord.objects.aggregate(s=Sum("study_minutes"))["s"] or 0
    post_count = DbPost.objects.count()
    exam_record_count = DbExamRecord.objects.count()
    return Response({
        "user_count": user_count,
        "course_count": course_count,
        "type_count": type_count,
        "progress_count": progress_count,
        "study_minutes": study_minutes,
        "post_count": post_count,
        "exam_record_count": exam_record_count,
    })


@api_view(["POST"])
@parser_classes([MultiPartParser, FormParser])
@permission_classes([IsAuthenticated, IsAdminUser])
def upload_image(request):
    """上传图片，返回可访问的 URL（用于课程封面等）"""
    f = request.FILES.get("file")
    if not f or not f.content_type.startswith("image/"):
        return Response({"detail": "请上传图片文件"}, status=status.HTTP_400_BAD_REQUEST)
    ext = os.path.splitext(f.name)[1] or ".jpg"
    name = f"{uuid.uuid4().hex}{ext}"
    subdir = "uploads"
    path = os.path.join(settings.MEDIA_ROOT, subdir)
    os.makedirs(path, exist_ok=True)
    full_path = os.path.join(path, name)
    with open(full_path, "wb") as fp:
        for chunk in f.chunks():
            fp.write(chunk)
    url = f"{settings.MEDIA_URL.rstrip('/')}/{subdir}/{name}"
    return Response({"url": url})


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated, IsAdminUser])
def config_list(request):
    if request.method == "GET":
        qs = DbSystemConfig.objects.all().order_by("config_key")
        data = [{"id": c.id, "config_key": c.config_key, "config_value": c.config_value, "remark": c.remark} for c in qs]
        return Response({"results": data})
    else:
        config_key = (request.data.get("config_key") or "").strip()
        config_value = request.data.get("config_value", "")
        remark = (request.data.get("remark") or "").strip()
        if not config_key:
            return Response({"detail": "config_key必填"}, status=status.HTTP_400_BAD_REQUEST)
        if DbSystemConfig.objects.filter(config_key=config_key).exists():
            return Response({"detail": "key已存在"}, status=status.HTTP_400_BAD_REQUEST)
        c = DbSystemConfig.objects.create(config_key=config_key, config_value=config_value, remark=remark or None)
        return Response({"id": c.id, "success": True}, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def config_detail(request, pk):
    try:
        c = DbSystemConfig.objects.get(pk=pk)
    except DbSystemConfig.DoesNotExist:
        return Response({"detail": "不存在"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        return Response({"id": c.id, "config_key": c.config_key, "config_value": c.config_value, "remark": c.remark})
    elif request.method == "PUT":
        c.config_value = request.data.get("config_value", c.config_value)
        if "remark" in request.data:
            c.remark = request.data["remark"] or None
        c.save()
        return Response({"success": True})
    else:
        c.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
