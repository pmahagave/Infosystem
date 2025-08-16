from django.urls import path
from django.contrib import admin
from testapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('exams/', views.exams_view),
    path('attendance/', views.attendance_view),
    path('fees/', views.fees_view),
]