from django.urls import path
from . import views


urlpatterns=[
path('',views.login_page,name='login_page'),
path('signup/',views.signup_page,name='signup_page'),
path('get_data_api/',views.get_data_api,name='get_data_api')

]