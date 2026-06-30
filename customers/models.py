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
    zip_code = models.IntegerField(default=00000, verbose_name="Zip Code")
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
        return self.image.ur

    def get_share_url(self, request):
        """Génère l'URL absolue complète (ex: https://monsite.com)"""
        path = reverse('product_detail', kwargs={'slug': self.slug})
        return request.build_absolute_uri(path)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.full_name())
        super().save(*args, **kwargs)
