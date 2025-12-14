from main.forms import TaskForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.shortcuts import render,redirect
from .models import Task
import re
from .forms import TaskForm,MailForm

rx = re.compile(r'\S+@\S+')
def index(request):
    tasks = Task.objects.order_by('-id')
    if request.method == "POST":
        s = request.POST['id']
        if s == '-1':
            mailform = MailForm(request.POST)
            if mailform.is_valid:
                if rx.search(request.POST.dict().get("mail")):
                    mailform.save()
        else:
            p = Task.objects.get(id=int(s))
            p.delete()
    mailform = MailForm()
    return render(request, 'main/index.html', {'title':'Головна сторінка', 'tasks':tasks, 'mailform':mailform})

def about(request):
    if request.method == "POST":
        mailform = MailForm(request.POST)
        if mailform.is_valid:
            if rx.search(request.POST.dict().get("mail")):
                mailform.save()
    mailform = MailForm()
    return render(request, 'main/about.html',{'title':'Про нас','mailform':mailform})

def create(request):
    if request.method == "POST":
        try:
            s = request.POST['id']
            mailform = MailForm(request.POST)
            if mailform.is_valid:
                if rx.search(request.POST.dict().get("mail")):
                    mailform.save()   
        except:
            form = TaskForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect("home")
    form = TaskForm()
    mailform = MailForm()
    context = {'title':'Нове завдання',
               'form' : form,
               'mailform': mailform,
               }
    return render(request, 'main/create.html', context) 
def signIn(request):
    error = "Sign Up"
    if request.method == "POST":
        username = request.POST.dict().get("username")
        password = request.POST.dict().get("pass")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            return redirect("home")
        else:
            error = "Введені некоректні данні"
    return render(request, 'main/signIn.html', {'error':error})
def signUp(request):
    error = "Sign Up"
    if request.method == "POST":
        email = request.POST.dict().get("email")
        password = request.POST.dict().get("pass")
        Rpassword = request.POST.dict().get("Rpass")
        username = request.POST.dict().get("username")
        if password == Rpassword and rx.search(email):
            try:
                userK = User.objects.create_user(username, email, password)
                userK.save()
                return redirect("sign-in")
            except:
                error = "Такий користувач вже існує"
        else:
            error = "Введені некоректні данні"
    return render(request, 'main/signUp.html',{'error': error})