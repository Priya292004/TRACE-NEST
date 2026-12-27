from django.urls import path
from . import views

urlpatterns = [
    path("new/", views.create_lost_report, name="create_lost_report"),
    path("<int:pk>/", views.lost_item_detail, name="lost_item_detail"),
    path("<int:pk>/edit/", views.edit_lost_report, name="edit_lost_report"),
]
