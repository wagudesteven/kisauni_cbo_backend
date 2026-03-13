from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EventViewSet, NewsItemViewSet, SliderImageViewSet

router = DefaultRouter()
router.register("events", EventViewSet)
router.register("news", NewsItemViewSet)
router.register("images", SliderImageViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
