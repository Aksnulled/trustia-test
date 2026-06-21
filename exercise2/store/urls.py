from django.urls import path
from . import views

urlpatterns = [
    # Root redirect
    path("", lambda r: __import__("django.shortcuts", fromlist=["redirect"]).redirect("product_list"), name="home"),

    # Products
    path("products/",                   views.product_list,   name="product_list"),
    path("products/new/",               views.product_create, name="product_create"),
    path("products/<int:pk>/edit/",     views.product_edit,   name="product_edit"),
    path("products/<int:pk>/delete/",   views.product_delete, name="product_delete"),

    # Invoices
    path("invoices/",                   views.invoice_list,   name="invoice_list"),
    path("invoices/new/",               views.invoice_create, name="invoice_create"),
    path("invoices/<int:pk>/",          views.invoice_detail, name="invoice_detail"),
]
