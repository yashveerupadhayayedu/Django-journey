from django.shortcuts import render
from django.http import HttpResponse

# def index(request):
#     return HttpResponse("Hello, world. You're at the BGMI index.")

# def yash(request):
#     return HttpResponse("Hello, Yashveer")

# def greet(request, name):
#     return HttpResponse(f"Hello, {name}!")
def index(request, name):
    return render(request, "web_files/index.html", {"name": name.capitalize()})

# def greet(request, name):
#     return render(request, "web_files/index.html", {"name": name.capitalize()})