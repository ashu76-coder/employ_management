from django.urls import path
from . views import home_view, employ_create, employ_list, employ_delete, employ_update


urlpatterns = [
    path('', home_view, name='home'),
    path('employ-create/', employ_create, name='employ_create'),
    path('employ_list/', employ_list, name='employ_list'),
    path('employ_delete/<int:record_id>', employ_delete, name='employ_delete'),
    path('employ_update/<int:record_id>', employ_update, name='employ_update')




]
        