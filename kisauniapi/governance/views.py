from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Count

from .models import (
    WelfareDistribution,
    GovernanceLeader, Constitution
)
from .serializers import (
    WelfareDistributionSerializer, GovernanceLeaderSerializer, ConstitutionSerializer,

)


class WelfareDistributionViewSet(viewsets.ModelViewSet):
    queryset = WelfareDistribution.objects.all().order_by("-date")
    serializer_class = WelfareDistributionSerializer


class GovernanceLeaderViewSet(viewsets.ModelViewSet):
    queryset = GovernanceLeader.objects.all()
    serializer_class = GovernanceLeaderSerializer


class ConstitutionViewSet(viewsets.ModelViewSet):
    queryset = Constitution.objects.all()
    serializer_class = ConstitutionSerializer

@api_view(["GET"])
def stats_view(request):
    return Response({
        "total_welfare_distributions": WelfareDistribution.objects.count()
    })
