from django.db import models
from django.conf import settings

class ScanResult(models.Model):
    INPUT_CHOICES = [('url','url'),('text','text'),('image','image')]
    VERDICT_CHOICES = [('safe','safe'),('suspicious','suspicious'),('dangerous','dangerous')]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    input_type = models.CharField(max_length=10, choices=INPUT_CHOICES)
    input_value = models.TextField()
    trust_score = models.IntegerField()
    verdict = models.CharField(max_length=20, choices=VERDICT_CHOICES)
    summary = models.TextField(default='')
    score_breakdown = models.JSONField(default=dict)
    raw_signals = models.JSONField(default=dict)
    ml_confidence = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        indexes = [models.Index(fields=['input_type', 'created_at']), models.Index(fields=['trust_score'])]

class ScanHistory(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    scan_result = models.ForeignKey(ScanResult, on_delete=models.CASCADE)
    label = models.CharField(max_length=200, blank=True)
    is_bookmarked = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
