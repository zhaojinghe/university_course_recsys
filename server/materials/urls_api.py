from django.urls import path
from . import views_api
app_name = "materials_api"
urlpatterns = [
    path("materials/", views_api.material_list),
    path("materials/<int:pk>/", views_api.material_detail),
]
