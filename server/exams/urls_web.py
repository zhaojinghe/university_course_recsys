from django.urls import path
from . import views_web

app_name = "exams"
urlpatterns = [
    path("exam/", views_web.exam_list, name="list"),
    path("exam/<int:pk>/", views_web.exam_detail, name="detail"),
    path("exam/<int:pk>/submit/", views_web.exam_submit, name="submit"),
    path("exam/result/<int:record_id>/", views_web.exam_result, name="result"),
]
