from django.db.models import Sum
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import get_object_or_404
from configapp.models import *


class EmployeeStatisticsView(APIView):

    def get(self, request, pk, year, month):
        employee = get_object_or_404(Employee, id=pk)

        orders = Order.objects.filter(
            employee=employee,
            order_date__year=year,
            order_date__month=month
        )

        clients_count = orders.values("client").distinct().count()
        products_count = OrderItem.objects.filter(order__in=orders).aggregate(total=Sum("quantity"))["total"] or 0
        sales_sum = orders.aggregate(total=Sum("total_price"))["total"] or 0

        data = {
            "employee_id": employee.id,
            "full_name": employee.full_name,
            "clients_count": clients_count,
            "products_count": products_count,
            "sales_sum": sales_sum,
            "year": year,
            "month": month
        }
        return Response(data, status=status.HTTP_200_OK)


class AllEmployeesStatisticsView(APIView):

    def get(self, request, year, month):
        employees = Employee.objects.all()
        result = []

        for employee in employees:
            orders = Order.objects.filter(
                employee=employee,
                order_date__year=year,
                order_date__month=month
            )

            clients_count = orders.values("client").distinct().count()
            products_count = OrderItem.objects.filter(order__in=orders).aggregate(total=Sum("quantity"))["total"] or 0
            sales_sum = orders.aggregate(total=Sum("total_price"))["total"] or 0

            result.append({
                "employee_id": employee.id,
                "full_name": employee.full_name,
                "clients_count": clients_count,
                "products_count": products_count,
                "sales_sum": sales_sum,
                "year": year,
                "month": month
            })

        return Response(result, status=status.HTTP_200_OK)


class ClientStatisticsView(APIView):

    def get(self, request, pk, year, month):
        client = get_object_or_404(Client, id=pk)

        orders = Order.objects.filter(
            client=client,
            order_date__year=year,
            order_date__month=month
        )

        products_count = OrderItem.objects.filter(order__in=orders).aggregate(total=Sum("quantity"))["total"] or 0
        sales_sum = orders.aggregate(total=Sum("total_price"))["total"] or 0

        data = {
            "client_id": client.id,
            "full_name": client.full_name,
            "products_count": products_count,
            "sales_sum": sales_sum,
            "year": year,
            "month": month
        }
        return Response(data, status=status.HTTP_200_OK)
