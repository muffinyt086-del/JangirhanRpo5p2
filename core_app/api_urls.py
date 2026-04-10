from django.urls import path
from .api import AdListCreateAPIView

urlpatterns = [
    path('ads/', AdListCreateAPIView.as_view(), name='api-ads'),
]
