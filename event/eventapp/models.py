from django.db import models

class register(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    
    password=models.CharField(max_length=128)

    def __str__(self):
        return f"{self.name}{self.email}"
    
class Blood_donor(models.Model):
    user=models.OneToOneField(register,on_delete=models.CASCADE)
    email=models.EmailField(default='bjhbgc@gmail.com')
    blood_group=models.CharField(max_length=10)
    location=models.CharField(max_length=200)
    phone_number=models.CharField(max_length=10)
    

    
    def __str__(self):
        return f"{self.user.name}{self.blood_group}"
