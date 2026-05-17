from django.urls import path
from . import views_web

app_name = "courses"
urlpatterns = [
    path("", views_web.index, name="index"),
    path("course/", views_web.course_list, name="list"),
    path("course/<int:pk>/", views_web.course_detail, name="detail"),
    path("search/", views_web.search, name="search"),
]
