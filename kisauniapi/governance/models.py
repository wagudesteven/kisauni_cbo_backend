from django.db import models

class GovernanceLeader(models.Model):
    name = models.CharField(max_length=255)
    position = models.CharField(max_length=255)  
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    role_description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.position} - {self.name}"

class Constitution(models.Model):
    title = models.CharField(max_length=255, default="Organization Constitution")
    file = models.FileField(upload_to="site/documents/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class WelfareDistribution(models.Model):
    title = models.CharField(max_length=255)
    date = models.DateTimeField()
    beneficiaries = models.PositiveIntegerField(default=0)
    notes = models.TextField(blank=True)

    def __str__(self):
        return self.title
