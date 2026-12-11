from django.urls import path
from . import views


urlpatterns = [
    path('', views.student_list, name='home'),
    path('add/', views.add_student, name='add'),
    path('update/<int:pk>' , views.update_info , name='update'),
    # path('delete/<int:pk>', views.delete_info, name='delete')
]
