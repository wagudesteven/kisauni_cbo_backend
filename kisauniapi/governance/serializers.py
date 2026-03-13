from rest_framework import serializers
from .models import (
   WelfareDistribution,
    GovernanceLeader, Constitution)

class WelfareDistributionSerializer(serializers.ModelSerializer):
    class Meta:
        model = WelfareDistribution
        fields = "__all__"


class GovernanceLeaderSerializer(serializers.ModelSerializer):
    class Meta:
        model = GovernanceLeader
        fields = "__all__"


class ConstitutionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Constitution
        fields = "__all__"