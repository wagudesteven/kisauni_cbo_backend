from django.contrib import admin
from .models import Member, Dependent, Document

admin.site.register(Member)
admin.site.register(Dependent)
admin.site.register(Document)

