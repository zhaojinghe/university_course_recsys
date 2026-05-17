import json
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from server.admin_auth import IsAdminUser
from rest_framework.permissions import IsAuthenticated
from .models import DbExam, DbExamQuestion, DbExamRecord


class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated, IsAdminUser])
def exam_list(request):
    if request.method == "GET":
        keyword = request.GET.get("keyword", "").strip()
        qs = DbExam.objects.select_related("course").all().order_by("-id")
        if keyword:
            qs = qs.filter(title__icontains=keyword)
        paginator = StandardPagination()
        page = paginator.paginate_queryset(qs, request)
        data = [{"id": e.id, "title": e.title, "course_id": e.course_id, "course_name": e.course.name if e.course else None, "total_score": e.total_score, "duration_minutes": e.duration_minutes, "start_time": e.start_time.isoformat() if e.start_time else None, "end_time": e.end_time.isoformat() if e.end_time else None} for e in page]
        return paginator.get_paginated_response(data)
    else:
        title = (request.data.get("title") or "").strip()
        course_id = request.data.get("course_id")
        total_score = request.data.get("total_score", 100)
        duration_minutes = request.data.get("duration_minutes", 60)
        if not title:
            return Response({"detail": "标题必填"}, status=status.HTTP_400_BAD_REQUEST)
        e = DbExam.objects.create(title=title, course_id=course_id, total_score=total_score, duration_minutes=duration_minutes)
        return Response({"id": e.id, "success": True}, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def exam_detail(request, pk):
    try:
        e = DbExam.objects.select_related("course").get(pk=pk)
    except DbExam.DoesNotExist:
        return Response({"detail": "不存在"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        questions = DbExamQuestion.objects.filter(exam_id=pk).order_by("sort_order", "id")
        q_data = [{"id": q.id, "question_type": q.question_type, "content": q.content, "options_json": q.options_json, "answer": q.answer, "score": q.score, "sort_order": q.sort_order} for q in questions]
        return Response({"id": e.id, "title": e.title, "course_id": e.course_id, "total_score": e.total_score, "duration_minutes": e.duration_minutes, "start_time": e.start_time.isoformat() if e.start_time else None, "end_time": e.end_time.isoformat() if e.end_time else None, "questions": q_data})
    elif request.method == "PUT":
        e.title = (request.data.get("title") or "").strip() or e.title
        if "course_id" in request.data:
            e.course_id = request.data["course_id"]
        if "total_score" in request.data:
            e.total_score = request.data["total_score"]
        if "duration_minutes" in request.data:
            e.duration_minutes = request.data["duration_minutes"]
        e.save()
        return Response({"success": True})
    else:
        e.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated, IsAdminUser])
def question_list(request, exam_id):
    if request.method == "GET":
        qs = DbExamQuestion.objects.filter(exam_id=exam_id).order_by("sort_order", "id")
        data = [{"id": q.id, "question_type": q.question_type, "content": q.content, "options_json": q.options_json, "answer": q.answer, "score": q.score, "sort_order": q.sort_order} for q in qs]
        return Response({"results": data})
    else:
        question_type = (request.data.get("question_type") or "choice").strip()
        content = (request.data.get("content") or "").strip()
        options_json = request.data.get("options_json", "")
        answer = (request.data.get("answer") or "").strip()
        score = request.data.get("score", 10)
        sort_order = request.data.get("sort_order", 0)
        if not content or not answer:
            return Response({"detail": "题目内容和答案必填"}, status=status.HTTP_400_BAD_REQUEST)
        q = DbExamQuestion.objects.create(exam_id=exam_id, question_type=question_type, content=content, options_json=options_json or None, answer=answer, score=score, sort_order=sort_order)
        return Response({"id": q.id, "success": True}, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated, IsAdminUser])
def question_detail(request, exam_id, pk):
    try:
        q = DbExamQuestion.objects.get(pk=pk, exam_id=exam_id)
    except DbExamQuestion.DoesNotExist:
        return Response({"detail": "不存在"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        return Response({"id": q.id, "question_type": q.question_type, "content": q.content, "options_json": q.options_json, "answer": q.answer, "score": q.score, "sort_order": q.sort_order})
    elif request.method == "PUT":
        q.content = (request.data.get("content") or "").strip() or q.content
        q.answer = (request.data.get("answer") or "").strip() or q.answer
        if "question_type" in request.data:
            q.question_type = request.data["question_type"]
        if "options_json" in request.data:
            q.options_json = request.data["options_json"] or None
        if "score" in request.data:
            q.score = request.data["score"]
        if "sort_order" in request.data:
            q.sort_order = request.data["sort_order"]
        q.save()
        return Response({"success": True})
    else:
        q.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(["GET"])
@permission_classes([IsAuthenticated, IsAdminUser])
def exam_record_list(request):
    exam_id = request.GET.get("exam_id")
    qs = DbExamRecord.objects.select_related("exam", "user").all().order_by("-submit_time")
    if exam_id:
        qs = qs.filter(exam_id=exam_id)
    paginator = StandardPagination()
    page = paginator.paginate_queryset(qs, request)
    data = [{"id": r.id, "exam_id": r.exam_id, "exam_title": r.exam.title, "user_id": r.user_id, "username": r.user.username, "score": r.score, "submit_time": r.submit_time.isoformat() if r.submit_time else None} for r in page]
    return paginator.get_paginated_response(data)
