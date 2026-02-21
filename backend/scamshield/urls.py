from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/auth/', include('accounts.urls')),
    path('api/v1/', include('scanner.urls')),
    path('api/v1/', include('community.urls')),
    path('api/v1/education/', include('education.urls')),
]
