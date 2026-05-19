from django.shortcuts import render, redirect, get_object_or_404
from .models import Item
from .forms import ItemForm
from django.contrib.admin.views.decorators import staff_member_required

def item_list(request):
    category = request.GET.get('category')

    if category:
        items = Item.objects.filter(category=category)
    else:
        items = Item.objects.all()

    categories = Item.CATEGORIES

    return render(request, 'lostfound/item_list.html', {
        'items': items,
        'categories': categories,
        'selected_category': category
    })

def add_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('item_list')
    else:
        form = ItemForm()

    return render(request, 'lostfound/add_item.html', {'form': form})

def contact(request):
    return render(request, 'lostfound/contact.html')

def item_detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    return render(request, 'lostfound/item_detail.html', {'item': item})

@staff_member_required
def delete_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    item.delete()
    return redirect('item_list')