from django.db import models

class EducationalContent(models.Model):
    CATEGORY_CHOICES = [('red_flags','red_flags'),('checklist','checklist'),('case_study','case_study'),('tip','tip')]
    title = models.CharField(max_length=255)
    content = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    display_order = models.IntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
