from django.db import models

class Task(models.Model):
    title =  models.CharField('title', max_length = 50)
    task =  models.TextField('description')

    def __str__(self):
        return self.title
    class Meta:
        verbose_name = "Завдання"
        verbose_name_plural = "Завдання"
class Mail(models.Model):
    mail =  models.CharField('mail', max_length = 50)

    def __str__(self):
        return self.mail
    class Meta:
        verbose_name = "Пошта"
        verbose_name_plural = "Пошти"