import os

from django.db.models.signals import post_delete, pre_save
from django.dispatch import receiver
from django.urls import reverse
from django.db import models
from django.templatetags.static import static
from django.utils.text import slugify


class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, verbose_name="Slug", blank=True, null=True)
    email = models.EmailField(max_length=100, verbose_name="Email")
    image = models.ImageField(upload_to='customers/profile', blank=True, null=True)
    phone_number = models.CharField(max_length=20)
    address = models.TextField()
    city = models.CharField(max_length=100)
    zip_code = models.IntegerField(default=0, verbose_name="Zip Code") # CORRECTION 2 : default=0
    country = models.CharField(max_length=100, verbose_name="Country")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'customer'
        verbose_name = 'Customer'
        verbose_name_plural = 'Customers'
        ordering = ('-created_at',)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

    def full_name(self):
        return f'{self.first_name} - {self.last_name}'

    def get_image_url(self):
        if not self.image:
            return static('/img/profile.png')
        return self.image.url # CORRECTION 1 : .url au lieu de .ur

    def get_share_url(self, request):
        """Génère l'URL absolue complète (ex: https://monsite.com)"""
        path = reverse('product_detail', kwargs={'slug': self.slug})
        return request.build_absolute_uri(path)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.full_name())
        super().save(*args, **kwargs)

# --- SIGNAL 1 : Suppression du fichier sur le disque après suppression en BDD ---
@receiver(post_delete, sender=Customer)
def auto_delete_file_on_delete_image(sender, instance, **kwargs):
    if instance.image and os.path.isfile(instance.image.path):
        os.remove(instance.image.path)

# --- SIGNAL 2 : Suppression de l'ancien fichier lors d'un remplacement (Update) ---
@receiver(pre_save, sender=Customer)
def auto_delete_file_on_change_image(sender, instance, **kwargs):
    if not instance.pk:
        return False
    try:
        old_instance = Customer.objects.get(pk=instance.pk)
        old_file = old_instance.image
    except Customer.DoesNotExist:
        return False

    new_file = instance.image
    # CORRECTION 3 : On vérifie que 'old_file' existe physiquement avant de lire son .path
    if old_file and old_file != new_file:
        if os.path.isfile(old_file.path):
            os.remove(old_file.path)
