from django.db import models

# Create your models here.
class Books(models.Model):
    status_choices=[
        ('To Read','To Read'),
        ('Reading','Reading'),
        ('Completed','Completed')
        
    ]
    title=models.TextField()
    author=models.TextField()
    status = models.CharField(max_length=20, choices=status_choices)
    rating=models.IntegerField(null=True,blank=True)
    added_date=models.DateTimeField(auto_now_add=True)
    
    def save(self,*args, **kwargs):
        if self.status != 'Completed':
            self.rating=None
            super().save(*args, **kwargs)
            
    def __str__(self):
        return self.title