from django.urls import path
from . import views_web

app_name = "materials"
urlpatterns = [
    path("materials/", views_web.material_list, name="list"),
]
