from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.
class ButterflyVarity(models.Model):
    BUTTERFLY_TYPES_CHOICE = [
        ('MH', 'Monarch'),
        ('ST', 'Swallowtail'),
        ('P', 'Painter'),
        ('BM', 'BlueMorpho'),
        ('CR', 'CommonRinglet'),
    ]
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='butterfly_images/')
    date = models.DateTimeField(default=timezone.now)
    type = models.CharField(max_length=2, choices=BUTTERFLY_TYPES_CHOICE)
    description = models.TextField(default='No description available.')
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.name
    
# One to many
class ButterflyReview(models.Model):
    butterfly = models.ForeignKey(ButterflyVarity, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    review_text = models.TextField()
    rating = models.PositiveIntegerField()
    comment = models.TextField()
    date_added = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.butterfly.name} review for {self.user.username}'
    

# Many to Many
class Store(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    butterfly_varieties = models.ManyToManyField(ButterflyVarity, related_name='stores')

    def __str__(self):
        return self.name
    
# One to one

class ButterflyCertificate(models.Model):
    butterfly = models.OneToOneField(ButterflyVarity, on_delete=models.CASCADE, related_name='certificate')
    certificate_number = models.CharField(max_length=100)
    issue_date = models.DateField(default=timezone.now)
    
    def __str__(self):
        return f'Certificate for {self.butterfly.name}'