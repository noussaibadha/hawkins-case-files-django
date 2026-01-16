from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CaseFileViewSet

router = DefaultRouter()
router.register(r"casefiles", CaseFileViewSet, basename="casefile")

urlpatterns = [
    path("", include(router.urls)),
]
