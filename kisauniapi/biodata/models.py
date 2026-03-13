from django.db import models

class Member(models.Model):
    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
    ]
    MARITAL_CHOICES = [
        ("single", "Single"),
        ("married", "Married"),
        ("divorced", "Divorced"),
        ("widowed", "Widowed"),
    ]
    WARD_CHOICES = [
        ("Bamburi", "Bamburi"),
        ("Junda", "Junda"),
        ("Magogoni", "Magogoni"),
        ("Mjambere", "Mjambere"),
        ("Mtopanga", "Mtopanga"),
        ("Mwakirunge", "Mwakirunge"),
        ("Shanzu", "Shanzu"),
        ("Diaspora", "Diaspora"),
    ]

    full_name = models.CharField(max_length=150)
    national_id = models.CharField(max_length=20, unique=True)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)
    physical_address = models.CharField(max_length=255)
    ward = models.CharField(max_length=50, choices=WARD_CHOICES)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=15, choices=GENDER_CHOICES)
    marital_status = models.CharField(max_length=20, choices=MARITAL_CHOICES)
    date_of_registration = models.DateField()
    contribution_consent = models.BooleanField(default=False)
    constitution_acknowledgment = models.BooleanField(default=False)
    data_consent = models.BooleanField(default=False)

    def __str__(self):
        return self.full_name


class Dependent(models.Model):
    DEPENDENT_CHOICES = [
        ("spouse", "Spouse"),
        ("child", "Child"),
        ("parent_guardian", "Parent/Guardian"),
        ("parent_in_law", "Parent-in-law"),
    ]

    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="dependents")
    dependent_type = models.CharField(max_length=20, choices=DEPENDENT_CHOICES)
    full_name = models.CharField(max_length=150)
    national_id = models.CharField(max_length=20, blank=True, null=True)
    date_of_birth = models.DateField()

    def __str__(self):
        return f"{self.full_name} ({self.dependent_type})"


class Document(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="documents")
    file = models.FileField(upload_to="documents/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Document for {self.member.full_name}"
