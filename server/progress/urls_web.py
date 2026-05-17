from django.urls import path
from . import views_web

app_name = "progress"
urlpatterns = [
    path("user/progress/", views_web.progress_list, name="list"),
]
