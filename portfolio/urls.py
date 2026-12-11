from django.urls import path
from .views import *

urlpatterns = [
    path('home/', home, name='home'),    
    path('registration/', registration, name='registration'),
    path('userLogin', userLogin, name='userLogin'),
    path('contact/', contact, name='contact'), 
    path('cv/', cv, name='cv'),     
    # path('addstudent/', addstudent, name='addstudent'),
    # path('studentIDcall/<int:id>', studentIDcall, name='studentIDcall'),
    # path('updatastudent', updatastudent, name='updatastudent'),
    # path('studentdet/<int:id>', studentdet, name='studentdet'),
    # path('signup/', signup, name='signup'),
    # path('signin/', signin, name='signin'),
    # path('change_password/', change_password, name='change_password'),
    # path('user_logout/', user_logout, name='user_logout'),
    # path('studentAddFrom/', studentAddFrom, name='studentAddFrom'),
    # path('studntUpdate/<int:id>', studntUpdate, name='studntUpdate'),
    # path('registration', registration, name='registration'),
    # path('userLogin', userLogin, name='userLogin'),
    path('portfolioUpdate/', portfolioUpdate, name='portfolioUpdate'),
    path('dashboard/', dashboard, name='dashboard'),
    path("logout/", user_logout, name="user_logout"),
]