from django.shortcuts import render
from .models import CakesVarity
from .forms import CakesVarity
from django.shortcuts import get_object_or_404

# Create your views here.
def all_cakes(request):
    chais = CakesVarity.objects.all()
    return render(request, 'cakes/all_cakes.html')



