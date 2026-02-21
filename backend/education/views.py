from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import EducationalContent
from .serializers import EducationalContentSerializer

class EducationListView(generics.ListAPIView):
    serializer_class = EducationalContentSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs = EducationalContent.objects.filter(is_published=True).order_by('display_order')
        c = self.request.query_params.get('category')
        if c:
            qs = qs.filter(category=c)
        return qs
