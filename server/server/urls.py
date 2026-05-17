"""
URL configuration for server project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("users.urls_web")),
    path("", include("courses.urls_web")),
    path("", include("progress.urls_web")),
    path("", include("reviews.urls_web")),
    path("", include("materials.urls_web")),
    path("", include("community.urls_web")),
    path("", include("exams.urls_web")),
    path("", include("recommendation.urls_web")),
    path("api/admin/", include("users.urls_api")),
    path("api/admin/", include("courses.urls_api")),
    path("api/admin/", include("progress.urls_api")),
    path("api/admin/", include("reviews.urls_api")),
    path("api/admin/", include("materials.urls_api")),
    path("api/admin/", include("community.urls_api")),
    path("api/admin/", include("exams.urls_api")),
    path("api/admin/", include("system.urls_api")),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
