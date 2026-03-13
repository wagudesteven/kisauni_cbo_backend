from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MemberViewSet, DependentViewSet, DocumentViewSet

router = DefaultRouter()
router.register("members", MemberViewSet)
router.register("dependents", DependentViewSet)
router.register("documents", DocumentViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
