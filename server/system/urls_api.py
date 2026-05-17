from django.urls import path
from . import views_api
app_name = "system_api"
urlpatterns = [
    path("dashboard/", views_api.dashboard),
    path("upload/", views_api.upload_image),
    path("configs/", views_api.config_list),
    path("configs/<int:pk>/", views_api.config_detail),
]
