from django.urls import path
from .views import index, update, verification_code, \
    login, register, china_map, logout,line

urlpatterns = [
    path('', index, name='index'),
    path('update/', update, name='update'),
    path('verification_code/', verification_code, name='verification_code'),
    path('login/', login, name='login'),
    path('register/', register, name='register'),
    path('china_map/', china_map, name='china_map'),
    path('logout/', logout, name='logout'),
    path('line/', line, name='line')
]
