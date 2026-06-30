from django import forms
from customers.models import Customer


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            'image',
            'first_name',
            'last_name',
            'email',
            'phone_number',
            'city',
            'country',
            'zip_code',
            'address',
        ]

        labels = {
            'image': 'Photo de profil',
            'first_name': 'Prénom',
            'last_name': 'Nom',
            'email': 'Adresse email',
            'phone_number': 'Numéro de téléphone',
            'city': 'Ville',
            'country': 'Pays',
            'zip_code': 'Code postal',
            'address': 'Adresse complète',
        }

        widgets = {
            'image': forms.FileInput(attrs={
                'class': 'block w-full text-sm text-zinc-400 file:mr-4 file:py-3 file:px-6 file:rounded-2xl file:border-0 file:text-sm file:font-medium file:bg-zinc-800 file:text-white hover:file:bg-zinc-700 transition-all',
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'w-full bg-zinc-900 border border-zinc-700 focus:border-blue-500 rounded-2xl px-6 py-4 text-white placeholder-zinc-500 focus:outline-none',
                'placeholder': 'Ex : Elias', 'required': 'required',
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'w-full bg-zinc-900 border border-zinc-700 focus:border-blue-500 rounded-2xl px-6 py-4 text-white placeholder-zinc-500 focus:outline-none',
                'placeholder': 'Ex : Milambo', 'required': 'required',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full bg-zinc-900 border border-zinc-700 focus:border-blue-500 rounded-2xl px-6 py-4 text-white placeholder-zinc-500 focus:outline-none',
                'placeholder': 'elias.milambo@emned.com', 'required': 'required',
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'w-full bg-zinc-900 border border-zinc-700 focus:border-blue-500 rounded-2xl px-6 py-4 text-white placeholder-zinc-500 focus:outline-none',
                'placeholder': '+256 756 77 112', 'required': 'required',
            }),
            'city': forms.TextInput(attrs={
                'class': 'w-full bg-zinc-900 border border-zinc-700 focus:border-blue-500 rounded-2xl px-6 py-4 text-white placeholder-zinc-500 focus:outline-none',
                'placeholder': 'Kampala', 'required': 'required',
            }),
            'country': forms.TextInput(attrs={
                'class': 'w-full bg-zinc-900 border border-zinc-700 focus:border-blue-500 rounded-2xl px-6 py-4 text-white placeholder-zinc-500 focus:outline-none',
                'placeholder': 'Uganda', 'required': 'required',
            }),
            'zip_code': forms.TextInput(attrs={
                'class': 'w-full bg-zinc-900 border border-zinc-700 focus:border-blue-500 rounded-2xl px-6 py-4 text-white placeholder-zinc-500 focus:outline-none',
                'placeholder': '55003',
            }),
            'address': forms.Textarea(attrs={
                'class': 'w-full bg-zinc-900 border border-zinc-700 focus:border-blue-500 rounded-2xl px-6 py-5 text-white placeholder-zinc-500 focus:outline-none',
                'rows': 4,
                'placeholder': '123 Hoeima road, Kampala...', 'required': 'required',
            }),
        }