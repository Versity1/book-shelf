from django.contrib import admin
from .models import Author
from django.contrib.auth.models import User
# Register your models here.
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'date_joined')
    search_fields = ('name', 'email')



admin.site.register(Author, AuthorAdmin)
