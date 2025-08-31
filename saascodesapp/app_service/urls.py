from django.urls import path
from . import views


urlpatterns=[
path('',views.show_services,name='show_service')

]