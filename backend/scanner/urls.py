from django.urls import path
from .views import ScanView, ScanHistoryView, ScanDetailView, ScanBookmarkView, HealthView

urlpatterns = [
    path('scan/', ScanView.as_view()),
    path('scans/history/', ScanHistoryView.as_view()),
    path('scans/<int:id>/', ScanDetailView.as_view()),
    path('scans/<int:id>/bookmark/', ScanBookmarkView.as_view()),
    path('health/', HealthView.as_view()),
]
