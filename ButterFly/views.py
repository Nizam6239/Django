from django.shortcuts import render
from .models import ButterflyVarity, Store
from django.shortcuts import get_object_or_404
from .forms import butterflyVarityForm

# Create your views here.
def all_butterfly(request):
    butterflies = ButterflyVarity.objects.all()
    return render(request, 'ButterFly/all_butterfly.html', {'butterflies': butterflies})

def butterfly_detail(request, butterfly_id):
    butterfly = get_object_or_404(ButterflyVarity, pk=butterfly_id)
    return render(request, 'ButterFly/butterfly_detail.html', {'butterfly': butterfly})

def butterfly_store_views(request):
    stores = None
    if request.method == 'POST':
        form = butterflyVarityForm(request.POST)
        if form.is_valid():
            butterfly_variety = form.cleaned_data['butterfly_variety']
            stores = Store.objects.filter(butterfly_varieties = butterfly_variety)
    else:
        form = butterflyVarityForm()
    return render(request, 'ButterFly/butterflyStore.html', {'stores' : stores, 'form' : form })

