from configapp.models import Employee, Client, Product, Order, OrderItem
from django.utils import timezone
from decimal import Decimal


def run():
    # Xodimlar
    emp1 = Employee.objects.create(full_name="Berkinov Bexruz", born_date="2007-04-13")
    emp2 = Employee.objects.create(full_name="Boylanov Adhambek", born_date="2006-03-20")

    # Mijozlar
    client1 = Client.objects.create(full_name="Nuraliyev Elbek", born_date="2009-07-01")
    client2 = Client.objects.create(full_name="Berkinov Elyor", born_date="2002-11-15")

    # Mahsulotlar
    product1 = Product.objects.create(product_name="Rentgen apparati", quantity=50, price=Decimal("12000.00"))
    product2 = Product.objects.create(product_name="Stetoskop", quantity=200, price=Decimal("35.00"))
    product3 = Product.objects.create(product_name="Termometr", quantity=150, price=Decimal("12.50"))

    # Buyurtma 1
    order1 = Order.objects.create(client=client1, employee=emp1, total_price=0, order_date=timezone.now())
    OrderItem.objects.create(order=order1, product=product1, quantity=1, price=Decimal("12000.00"))
    OrderItem.objects.create(order=order1, product=product2, quantity=2, price=Decimal("70.00"))
    order1.total_price = Decimal("12070.00")
    order1.save()

    # Buyurtma 2
    order2 = Order.objects.create(client=client2, employee=emp2, total_price=0, order_date=timezone.now())
    OrderItem.objects.create(order=order2, product=product2, quantity=5, price=Decimal("175.00"))
    OrderItem.objects.create(order=order2, product=product3, quantity=10, price=Decimal("125.00"))
    order2.total_price = Decimal("300.00")
    order2.save()

    print("✅ Ma’lumotlar databasega qo‘shildi!")
