from tkinter.font import names

from django.shortcuts import render, redirect
from django.views.generic import ListView, TemplateView
from pyexpat.errors import messages

from .models import *

# Create your views here.
# def index(request):
#     hero = Hero.objects.first()
#     return render(request, "ish/index.html", {'hero':hero})


class Index(TemplateView):
    template_name = "ish/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['hero'] = Hero.objects.first()
        context['me']  = Me.objects.all()
        context['skills1'] = Skills.objects.all()[:4]
        context['skills2'] = Skills.objects.all()[4:8]
        context['educations'] = Rezume.objects.first()
        context['githubs'] = Github.objects.all()
        context['services'] = Services.objects.all()
        return context

    def post(self,request,*args,**kwargs):
        if request.method == "POST":
            name = request.POST.get("name")
            email = request.POST.get("email")
            subject = request.POST.get("subject")
            message = request.POST.get("message")
            Contact.objects.create(name=name, email=email, subject=subject, message=message)
        return redirect('index')
