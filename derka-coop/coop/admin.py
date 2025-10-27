from django.contrib import admin
from .models import Cooperative, Member, Product, Production, Order, Training

admin.site.register(Cooperative)
admin.site.register(Member)
admin.site.register(Product)
admin.site.register(Production)
admin.site.register(Order)
admin.site.register(Training)
