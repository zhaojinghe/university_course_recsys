from django.urls import path
from . import views_web

app_name = "recommendation"
urlpatterns = [
    path("recommend/", views_web.recommend_page, name="recommend"),
]
