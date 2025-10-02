from django.urls import path
from configapp.views import *


# urlpatterns = [
#     path("statistics/employee/<int:pk>/<int:year>/<int:month>/", EmployeeStatisticsView.as_view(),name="employee-stat"),
#     path("employee/statistics/<int:year>/<int:month>/", AllEmployeesStatisticsView.as_view(), name="all-employee-stat"),
#     path("statistics/client/<int:pk>/<int:year>/<int:month>/", ClientStatisticsView.as_view(), name="client-stat"),
# ]

urlpatterns = [
    path("statistics/employee/<int:pk>/<int:year>/<int:month>/", EmployeeStatisticsView.as_view(), name="employee-stat"),
    path("employee/statistics/<int:year>/<int:month>/", AllEmployeesStatisticsView.as_view(), name="all-employee-stat"),
    path("statistics/client/<int:pk>/<int:year>/<int:month>/", ClientStatisticsView.as_view(), name="client-stat"),
]