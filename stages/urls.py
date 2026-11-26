from django.urls import path
from . import views

app_name = "stages"

urlpatterns = [
    path("", views.stages_list, name="stages_list"),
    path("statistics/", views.statistics, name="statistics"),
    path("<int:stage_id>/", views.stage_detail, name="stage_detail"),
]