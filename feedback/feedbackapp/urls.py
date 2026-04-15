from django.urls import path
from feedbackapp import views

urlpatterns = [
    path("", views.feedback, name="feedback")
]