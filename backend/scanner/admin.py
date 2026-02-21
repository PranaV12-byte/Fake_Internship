from django.contrib import admin
from .models import ScanResult, ScanHistory
admin.site.register(ScanResult)
admin.site.register(ScanHistory)
