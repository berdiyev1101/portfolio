from unittest.mock import mock_open

from django.db import models

class Hero(models.Model):
    title = models.CharField(max_length=50)
    image = models.ImageField(upload_to="images/")

    def __str__(self):
        return self.title

class Me(models.Model):
    about = models.TextField(max_length=300)
    title = models.CharField(max_length=100)
    birthday = models.DateField()
    phone_number = models.CharField(max_length=30)
    age = models.PositiveIntegerField()
    degree = models.CharField(max_length=50)
    email = models.EmailField()
    freelance = models.CharField(max_length=20)
    text = models.TextField(max_length=500)
    image = models.ImageField(upload_to="images/", default=False)
    city = models.CharField(max_length=60, default=False)

    def __str__(self):
        return self.email

class Skills(models.Model):
    title = models.CharField(max_length=50)
    percent = models.IntegerField()

    def __str__(self):
        return self.title

class Rezume(models.Model):
    university = models.CharField(max_length=150)
    university_year = models.CharField(max_length=15)
    faculty = models.CharField(max_length=50)
    faculty_about = models.TextField(max_length=500)
    coursework = models.CharField(max_length=15)
    coursework_year = models.CharField(max_length=15)
    course_bias = models.CharField(max_length=50)
    coursework_about = models.TextField(max_length=200)
    experience = models.CharField(max_length=30)
    experience_about = models.TextField(max_length=300)
    specialist = models.CharField(max_length=250)

    def __str__(self):
        return self.university

class Github(models.Model):
    title = models.CharField(max_length=100)
    url = models.CharField(max_length=150,default=False)

    def __str__(self):
        return self.title

class Services(models.Model):
    title = models.CharField(max_length=100)
    info = models.TextField(max_length=500)
    url = models.CharField(max_length=150)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Service"
        verbose_name_plural = "Services"


class Contact(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    subject = models.CharField(max_length=50)
    message = models.TextField(max_length=300)

    def __str__(self):
        return self.name
