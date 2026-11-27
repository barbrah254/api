from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .forms import SaleForm
from .models import Product, Sale


class ApplicationViewTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            product_name='Test product',
            buying_price='10.00',
            selling_price='15.00',
            quantity=4,
            low_stock_limit=5,
        )

    def test_dashboard_and_low_stock_pages_render(self):
        dashboard_response = self.client.get(reverse('dashboard'))
        low_stock_response = self.client.get(reverse('low_stock'))

        self.assertEqual(dashboard_response.status_code, 200)
        self.assertEqual(low_stock_response.status_code, 200)
        self.assertContains(low_stock_response, self.product.product_name)

    def test_delete_product_requires_post(self):
        url = reverse('delete_product', args=[self.product.id])

        response = self.client.get(url)
        self.assertEqual(response.status_code, 405)
        self.assertTrue(Product.objects.filter(id=self.product.id).exists())

        response = self.client.post(url)
        self.assertRedirects(response, reverse('products'))
        self.assertFalse(Product.objects.filter(id=self.product.id).exists())

    def test_sale_form_rejects_zero_quantity(self):
        form = SaleForm(data={
            'product': self.product.id,
            'quantity_sold': 0,
        })

        self.assertFalse(form.is_valid())
        self.assertIn('quantity_sold', form.errors)

    def test_record_sale_updates_inventory(self):
        response = self.client.post(reverse('record_sale'), {
            'product': self.product.id,
            'quantity_sold': 2,
        })

        self.assertRedirects(response, reverse('products'))
        self.product.refresh_from_db()
        self.assertEqual(self.product.quantity, 2)
        self.assertEqual(Sale.objects.get().total_amount, Decimal('30.00'))

    def test_main_pages_render(self):
        urls = [
            reverse('home'),
            reverse('products'),
            reverse('add_product'),
            reverse('edit_product', args=[self.product.id]),
            reverse('record_sale'),
            reverse('sales_history'),
        ]

        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

        self.assertContains(
            self.client.get(reverse('products')),
            'Are you sure you want to delete this product?',
        )
