from rest_framework import serializers
from .models import Member, Dependent, Document

class DependentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dependent
        fields = "__all__"

    def validate(self, data):
        member = data.get("member")
        if member and member.dependents.count() >= 3:
            raise serializers.ValidationError(
                "A member cannot have more than 3 dependents."
            )
        return data

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = "__all__"


class MemberSerializer(serializers.ModelSerializer):
    dependents = DependentSerializer(many=True, read_only=True)
    documents = DocumentSerializer(many=True, read_only=True)

    class Meta:
        model = Member
        fields = "__all__"
