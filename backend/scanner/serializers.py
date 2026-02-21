from rest_framework import serializers
from .models import ScanResult, ScanHistory

class ScanRequestSerializer(serializers.Serializer):
    input_type = serializers.ChoiceField(choices=['url','text'])
    input_value = serializers.CharField()

class ScanResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = ScanResult
        fields = '__all__'

class ScanHistorySerializer(serializers.ModelSerializer):
    input_type = serializers.CharField(source='scan_result.input_type', read_only=True)
    input_value = serializers.CharField(source='scan_result.input_value', read_only=True)
    trust_score = serializers.IntegerField(source='scan_result.trust_score', read_only=True)
    verdict = serializers.CharField(source='scan_result.verdict', read_only=True)
    class Meta:
        model = ScanHistory
        fields = ['id','input_type','input_value','trust_score','verdict','created_at','is_bookmarked']
