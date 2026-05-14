from django.db import models

# Create your models here.
class Inputs(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField(max_length=3)
    email=models.EmailField(unique=True,blank=True)
    def __str__(self):
        return self.name

class relationship(models.Model):
    Bio=models.TextField(null=True,blank=True)
    user=models.ForeignKey(Inputs,on_delete=models.CASCADE,related_name='bio_text')