from django.db import models

# Create your models here.

from django.core.exceptions import ValidationError

class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.FloatField()
    image_name = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        # تحقق من الاسم
        if not self.name:
            raise ValidationError({'name': 'Name is required'})

        # تحقق من السعر
        if self.price < 0:
            raise ValidationError({'price': 'Price must be a positive number'})

        # مثال على تحقق إضافي: طول الاسم
        if len(self.name) > 100:
            raise ValidationError({'name': 'Name is too long (max 100 chars)'})

    def save(self, *args, **kwargs):
        # قبل الحفظ، شغل clean() للتحقق
        self.clean()
        super().save(*args, **kwargs)
