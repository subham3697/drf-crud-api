from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=100)

    def __str__(self):
        return self.name


from django.db import models


class OldStudent(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=100)
    
    

    class Meta:
        db_table = "OldStudent"  
        managed = False  

    def __str__(self):
        return self.name


class NewStudent(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=100)
    joined_on = models.DateField(auto_now_add=True)

    class Meta:
        db_table = "NewStudent"  
        managed = True  

    def __str__(self):
        return self.name
