from django.shortcuts import render
from django.http import JsonResponse, HttpResponseBadRequest


def index(request):
    return render(request, 'scroll/index.html')

def posts(request):

    start = int(request.GET.get("start") or 0)
    end = int(request.GET.get("end") or 0)

    if (start == 0 and end == 0) or end == 0:
        return HttpResponseBadRequest("GET request is forbidden")
    data = []
    for i in range(start, end+1):
        data.append(f"POST {i}")

    return JsonResponse({"posts": data})