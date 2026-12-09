from django.shortcuts import render
import datetime as dt

def index(request):
    now = dt.datetime.now()
    return render(request, "diwali/index.html", {
        "diwali": now.month == 11 and now.day == 8
    })
