from django.urls import path
from . import views_api
app_name = "exams_api"
urlpatterns = [
    path("exams/", views_api.exam_list),
    path("exams/<int:pk>/", views_api.exam_detail),
    path("exams/<int:exam_id>/questions/", views_api.question_list),
    path("exams/<int:exam_id>/questions/<int:pk>/", views_api.question_detail),
    path("exam-records/", views_api.exam_record_list),
]
