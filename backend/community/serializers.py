from rest_framework import serializers
from .models import CommunityReport, ReportVote

class CommunityReportSerializer(serializers.ModelSerializer):
    reporter_username = serializers.CharField(source='reporter.username', read_only=True)
    class Meta:
        model = CommunityReport
        fields = '__all__'
        read_only_fields = ['reporter','status','upvotes','downvotes']

class VoteSerializer(serializers.Serializer):
    vote_type = serializers.ChoiceField(choices=['upvote','downvote'])
