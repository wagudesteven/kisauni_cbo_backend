from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Count

from .models import (
    SliderImage, Event, NewsItem
)
from .serializers import (
    SliderImageSerializer, EventSerializer,
    NewsItemSerializer
)

class SliderImageViewSet(viewsets.ModelViewSet):
    queryset = SliderImage.objects.all().order_by("order")
    serializer_class = SliderImageSerializer


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all().order_by("-date")
    serializer_class = EventSerializer
    
class NewsItemViewSet(viewsets.ModelViewSet):
    queryset = NewsItem.objects.all().order_by("-published_at")
    serializer_class = NewsItemSerializer
    
@api_view(["GET"])
def stats_view(request):
    return Response({
        "total_events": Event.objects.count(),
    })