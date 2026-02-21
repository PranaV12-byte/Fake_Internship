from django.db import models
from django.conf import settings

class CommunityReport(models.Model):
    CATEGORY_CHOICES = [('scholarship','scholarship'),('internship','internship'),('job','job'),('other','other')]
    STATUS_CHOICES = [('pending','pending'),('verified','verified'),('rejected','rejected')]
    reporter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    reported_url = models.URLField(max_length=500, blank=True)
    reported_org_name = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    upvotes = models.IntegerField(default=0)
    downvotes = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [models.Index(fields=['reported_url']), models.Index(fields=['reported_org_name']), models.Index(fields=['category', 'status'])]

class ReportVote(models.Model):
    VOTE_CHOICES = [('upvote','upvote'),('downvote','downvote')]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    report = models.ForeignKey(CommunityReport, on_delete=models.CASCADE)
    vote_type = models.CharField(max_length=10, choices=VOTE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user','report')
