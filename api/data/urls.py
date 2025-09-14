from django.urls import path
from .views import FormDataListCreate, FormDataDetail

urlpatterns = [
   
   path('formdata/', FormDataListCreate.as_view(), name='formdata-list-create'),
   path('update_delete/<int:id>/', FormDataDetail.as_view(), name='formdata-detail'),
]