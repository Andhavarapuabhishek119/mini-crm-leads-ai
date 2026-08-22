from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import LeadViewSet, health, login
router = DefaultRouter()
router.register("leads", LeadViewSet, basename="lead")
urlpatterns = [path("health/", health), path("auth/login/", login), path("", include(router.urls))]
