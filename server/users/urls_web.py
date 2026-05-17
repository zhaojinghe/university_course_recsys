from django.urls import path
from . import views_web

app_name = "users"
urlpatterns = [
    path("login/", views_web.login_page, name="login"),
    path("login/submit/", views_web.login_submit, name="login_submit"),
    path("logout/", views_web.logout_view, name="logout"),
    path("register/", views_web.register_page, name="register"),
    path("register/submit/", views_web.register_submit, name="register_submit"),
    path("user/center/", views_web.center, name="center"),
]
