from django.contrib import admin
from django.urls import path
from records import views
from django.http import HttpResponse

urlpatterns = [
    path('', lambda request: HttpResponse("Django App Running")),
    path('admin/', admin.site.urls),
    path('add/', views.add_record),
    path('show/', views.show_records),
]

