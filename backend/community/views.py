from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.db.models import Q
from django.shortcuts import get_object_or_404
from .models import CommunityReport, ReportVote
from .serializers import CommunityReportSerializer, VoteSerializer

class ReportsListCreateView(generics.ListCreateAPIView):
    queryset = CommunityReport.objects.all().order_by('-created_at')
    serializer_class = CommunityReportSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAuthenticated()]
        return [AllowAny()]

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.query_params.get('search')
        if q:
            qs = qs.filter(Q(reported_url__icontains=q)|Q(reported_org_name__icontains=q)|Q(description__icontains=q))
        cat = self.request.query_params.get('category')
        if cat:
            qs = qs.filter(category=cat)
        status = self.request.query_params.get('status')
        if status:
            qs = qs.filter(status=status)
        return qs

    def perform_create(self, serializer):
        serializer.save(reporter=self.request.user)

class ReportDetailView(generics.RetrieveAPIView):
    queryset = CommunityReport.objects.all()
    serializer_class = CommunityReportSerializer
    permission_classes = [AllowAny]

class VoteView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, id):
        report = get_object_or_404(CommunityReport, id=id)
        s = VoteSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        vote, _ = ReportVote.objects.update_or_create(user=request.user, report=report, defaults={'vote_type': s.validated_data['vote_type']})
        report.upvotes = ReportVote.objects.filter(report=report, vote_type='upvote').count()
        report.downvotes = ReportVote.objects.filter(report=report, vote_type='downvote').count()
        report.save()
        return Response({'report_id': report.id, 'upvotes': report.upvotes, 'downvotes': report.downvotes, 'user_vote': vote.vote_type})

class ReportSearchView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        q = request.query_params.get('q', '')
        qs = CommunityReport.objects.filter(Q(reported_url__icontains=q)|Q(reported_org_name__icontains=q))
        return Response({'found': qs.exists(), 'count': qs.count(), 'results': CommunityReportSerializer(qs[:10], many=True).data})
