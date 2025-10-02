from django.contrib import admin
from configapp.models import *
admin.site.register([Employee,Client,Product,Order])