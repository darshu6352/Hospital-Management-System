from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from . import views



urlpatterns = [
        path('information/',views.information, name="information"),
        path('',views.home, name="home"),
        path('aboute/',views.aboute, name="aboute"),
        #path('problems/',views.problems, name="problems"),
        path('body_content/', views.body_content, name='body_content'),

        #**************************adminsite***************************** 
        
        
        path('Deshbord/',views.Deshbord, name="Deshbord"),
        
        path('Add_Doctor/',views.Add_Doctor, name="Doctor"),
        path('delete/doctor/<int:id>/', views.del_Doctor, name="del_Doctor"),
        path('Dashbord/edit/doctor/<int:id>/', views.edit_Doctor, name="edit_Doctor"),


        path('Patient_info/',views.Patient_info, name="Patient_info"),
        path('delete/<int:id>/', views.del_Patient, name="del_Patient"),
        path('Dashbord/edit/patient/<int:id>/', views.edit_Patient, name="edit_Patient"),

        path('Add_Problems/',views.Add_Problems, name="Problems"),
        path('delete/product/<int:id>/',views.del_problem, name="del_problem"),
        path('Dashbord/edit/product/<int:id>/',views.edit_problem, name="edit_problem"),

        path('product/<int:id>/',views.product_detail, name="product_detail"), 




        
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
