from django.urls import path, include
from rest_framework import routers
from api.views import *


router = routers.DefaultRouter()

# Wire up our API using automatic URL routing.
# Additionally, we include login URLs for the browsable API.
urlpatterns = [
    path('api-v1/', APIListView.as_view(), name='api-overview'),
    path('api-v1/<str:ksm>', APIListView.as_view()),
    path('api-v1/<str:ksm>/<str:book>/', get_athar_book), 
    path('api-v1/<str:ksm>/<str:book>/<int:num>/', get_athar_by_num), 
]