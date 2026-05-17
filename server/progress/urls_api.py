from django.urls import path
from . import views_api
app_name = "progress_api"
urlpatterns = [path("progress/", views_api.progress_list)]
