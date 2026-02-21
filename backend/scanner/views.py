from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import status
from django.shortcuts import get_object_or_404
from .serializers import ScanRequestSerializer, ScanResultSerializer, ScanHistorySerializer
from .models import ScanResult, ScanHistory
from .services.url_analyzer import analyze_url
from .services.text_analyzer import analyze_text
from .services.ml_predictor import predict_scam_probability
from .services.score_calculator import calculate_trust_score

class ScanView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        s = ScanRequestSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        input_type = s.validated_data['input_type']
        input_value = s.validated_data['input_value']
        url_signals = analyze_url(input_value) if input_type == 'url' else {}
        text_signals = analyze_text(input_value)
        ml = predict_scam_probability(text_signals, url_signals)
        trust_score, verdict = calculate_trust_score(url_signals, text_signals, ml)
        scan = ScanResult.objects.create(
            user=request.user if request.user.is_authenticated else None,
            input_type=input_type, input_value=input_value, trust_score=trust_score, verdict=verdict,
            summary='Automated risk assessment generated.',
            score_breakdown={'url': url_signals, 'text': text_signals},
            raw_signals={'url': url_signals, 'text': text_signals},
            ml_confidence=ml,
            ip_address=request.META.get('REMOTE_ADDR')
        )
        if request.user.is_authenticated:
            ScanHistory.objects.create(user=request.user, scan_result=scan)
        return Response(ScanResultSerializer(scan).data)

class ScanHistoryView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        qs = ScanHistory.objects.filter(user=request.user).order_by('-created_at')
        return Response({'count': qs.count(), 'results': ScanHistorySerializer(qs[:50], many=True).data})

class ScanDetailView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, id):
        scan = get_object_or_404(ScanResult, id=id, user=request.user)
        return Response(ScanResultSerializer(scan).data)

class ScanBookmarkView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, id):
        history = get_object_or_404(ScanHistory, user=request.user, scan_result_id=id)
        history.is_bookmarked = not history.is_bookmarked
        history.save()
        return Response({'id': id, 'is_bookmarked': history.is_bookmarked})

class HealthView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        return Response({'status':'ok'})
