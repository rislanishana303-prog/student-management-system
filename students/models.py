from django.db import models

class Student(models.Model):
    GENDER_CHOICES=[('M','Male'),('F','Female'),('O','Other'),]

    COURSE_CHOICES=[
        ('Python Django', 'Python Django'),
        ('Generative AI', 'Generative AI'),
        ('Digital Marketing', 'Digital Marketing'),
        ('Web Development', 'Web Development'),
    ]

    STATUS_CHOICES=[
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    ]

    
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    course = models.CharField(max_length=50, choices=COURSE_CHOICES)
    address = models.TextField(blank=True)
    photo = models.ImageField(upload_to='student_photos/', blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)  


    
    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name