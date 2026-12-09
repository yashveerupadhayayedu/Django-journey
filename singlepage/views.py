from django.shortcuts import render
from django.http import HttpResponse, Http404
from .models import Texts

def index(request):
    return render(request, 'singlepage/text.html')

def section(request, num):
    if 1 <= num <=3:
        text = Texts.objects.get(id=num)
        return HttpResponse(text)
    else:
        raise Http404("Not Found")
