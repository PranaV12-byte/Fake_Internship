from django.urls import path
from .views import ReportsListCreateView, ReportDetailView, VoteView, ReportSearchView

urlpatterns = [
    path('reports/', ReportsListCreateView.as_view()),
    path('reports/<int:pk>/', ReportDetailView.as_view()),
    path('reports/<int:id>/vote/', VoteView.as_view()),
    path('reports/search/', ReportSearchView.as_view()),
]
