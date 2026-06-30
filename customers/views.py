from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from customers.models import Customer
from customers.forms import CustomerForm


def index(request):
    customers = Customer.objects.all().order_by('-created_at')
    context = {'customers': customers}
    return render(request, 'customers/index.html', context)


def search_customer(request):
    """Recherche avec HTMX"""
    query = request.GET.get('search', '').strip()
    customers = Customer.objects.all().order_by('-created_at')

    if query:
        customers = customers.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(email__icontains=query)
        )

    context = {'customers': customers}
    return render(request, 'customers/partials/table.html', context)  # On retourne seulement la table


def create_customer(request):
    """Création d'un client"""
    if request.method == 'POST':
        form = CustomerForm(request.POST, request.FILES)  # Important pour l'image
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Client ajouté avec succès !')
            return redirect('index')
        else:
            messages.error(request, '❌ Erreur lors de la création')
    else:
        form = CustomerForm()

    return render(request, 'customers/partials/create.html', {'form': form})


def read_customer(request, pk):
    """Détails d'un client"""
    customer = get_object_or_404(Customer, pk=pk)
    return render(request, 'customers/partials/read.html', {'customer': customer})


def update_customer(request, pk):
    """Modification d'un client"""
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        form = CustomerForm(request.POST, request.FILES, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Client modifié avec succès !')
            return redirect('index')
        else:
            messages.error(request, '❌ Erreur lors de la modification')
    else:
        form = CustomerForm(instance=customer)

    return render(request, 'customers/partials/update.html', {
        'form': form,
        'customer': customer
    })


def delete_customer(request, pk):
    """Suppression d'un client"""
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        customer.delete()
        messages.success(request, '🗑️ Client supprimé avec succès !')
        return redirect('index')

    return render(request, 'customers/partials/delete.html', {'customer': customer})

def custom_404(request, exception):
    return render(request, '404.html', status=404)