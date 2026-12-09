from django.urls import path
from . import views

urlpatterns = [
    path('<str:name>', views.index, name='index'),
    # path('yash', views.yash, name='yash')
    # path('<str:name>', views.greet, name='greet')
    # path('<str:name>', views.greet, name='greet')
]