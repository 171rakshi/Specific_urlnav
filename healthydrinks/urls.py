from django.urls import path
from healthydrinks.views import *
app_name='healthydrinks'

urlpatterns=[
    path('limejuice/',limejuice,name='limejuice')
]