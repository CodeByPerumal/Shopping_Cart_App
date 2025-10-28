from django.shortcuts import render
from cart import forms

def home_view(request):
    return render(request, 'home.html')
def add_item_view(request):
    form = forms.AddItemForm()
    if request.method == 'POST':
        name = request.POST['name']
        quantity = request.POST['quantity']
        request.session[name] = quantity
    return render(request, 'add_item.html', {'form': form})

def display_items_view(request):
    return render(request, 'display_items.html')
