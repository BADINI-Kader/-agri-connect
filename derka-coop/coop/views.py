from django.http import JsonResponse
from .models import Cooperative

def index(request):
    cooperatives = list(Cooperative.objects.values('id', 'name'))
    return JsonResponse({'cooperatives': cooperatives})
