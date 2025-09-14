from django.db import models

class FormData(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    phone = models.CharField(max_length=15)
    selectedItems = models.JSONField(default=list)
    
    def __str__ (self):
        return self.name
