from typing import Text
from .models import Task,Mail
from django.forms import ModelForm,TextInput,Textarea

class TaskForm(ModelForm):
    class Meta:
        model = Task
        fields = ["title","task"]
        widgets = {
            "title":TextInput(attrs={
                'class': "form-control",
                'placeholder' : "Введіть назву"
            }),
            "task":Textarea(attrs={
                'class': "form-control",
                'placeholder' : "Введіть опис"
            })
        }
class MailForm(ModelForm):
    class Meta:
        model = Mail
        fields = ["mail"]
        widgets = {"mail":TextInput(attrs={'class': "form-control",'placeholder' : "Введіть пошту"})}