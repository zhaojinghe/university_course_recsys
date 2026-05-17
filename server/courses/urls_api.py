from django.urls import path
from . import views_api

app_name = "courses_api"
urlpatterns = [
    path("course-types/", views_api.course_type_list),
    path("course-types/<int:pk>/", views_api.course_type_detail),
    path("courses/", views_api.course_list),
    path("courses/<int:pk>/", views_api.course_detail),
]
