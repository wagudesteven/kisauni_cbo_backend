from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GovernanceLeaderViewSet, WelfareDistributionViewSet, ConstitutionViewSet

router = DefaultRouter()
router.register("leadership", GovernanceLeaderViewSet)
router.register("welfare", WelfareDistributionViewSet)
router.register("constitution", ConstitutionViewSet)

urlpatterns = [
    path("", include(router.urls)),
]