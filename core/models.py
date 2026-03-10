from django.db import models

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=50)
    phone = models.CharField(max_length=11)
    email = models.EmailField(default='chinua@gmail.com')
    date_joined = models.DateTimeField(null=True, blank=True, auto_now_add=True)

    def __str__(self):
        return f"{self.name} | {self.phone}"