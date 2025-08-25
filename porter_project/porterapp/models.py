from django.db import models
from django.template.defaultfilters import slugify


# Create your models here.
class Service(models.Model):
    """Cards on the homepage like Porter – House Shifting, Truck on Rent, etc."""
    name = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    image_url = models.URLField(blank=True)  # To store service image link
    slug = models.SlugField(max_length=140, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class FAQ(models.Model):
    """Frequently Asked Questions on homepage"""
    question = models.CharField(max_length=255)
    answer = models.TextField()

    def __str__(self):
        return self.question[:50]
