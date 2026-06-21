from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator

from .models import Product, Invoice, InvoiceItem

PAGINATE_BY = getattr(settings, "PAGINATE_BY", 5)


# ─── Products ────────────────────────────────────────────────────────────────

def product_list(request):
    qs = Product.objects.all().order_by("id")
    page_obj = Paginator(qs, PAGINATE_BY).get_page(request.GET.get("page"))
    return render(request, "store/product_list.html", {"page_obj": page_obj})


def product_create(request):
    if request.method == "POST":
        Product.objects.create(
            name=request.POST["name"],
            price=request.POST["price"],
            expiration_date=request.POST["expiration_date"],
        )
        return redirect("product_list")
    return render(request, "store/product_form.html", {"action": "New"})


def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.name            = request.POST["name"]
        product.price           = request.POST["price"]
        product.expiration_date = request.POST["expiration_date"]
        product.save()
        return redirect("product_list")
    return render(request, "store/product_form.html", {"action": "Edit", "product": product})


def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.delete()
        return redirect("product_list")
    return render(request, "store/product_delete.html", {"product": product})


# ─── Invoices ────────────────────────────────────────────────────────────────

def invoice_list(request):
    qs = Invoice.objects.all().order_by("-created_at")
    page_obj = Paginator(qs, PAGINATE_BY).get_page(request.GET.get("page"))
    return render(request, "store/invoice_list.html", {"page_obj": page_obj})


def invoice_create(request):
    products = Product.objects.all().order_by("name")
    if request.method == "POST":
        invoice = Invoice.objects.create()
        has_items = False
        for product in products:
            qty = int(request.POST.get(f"qty_{product.id}", 0) or 0)
            if qty > 0:
                InvoiceItem.objects.create(invoice=invoice, product=product, quantity=qty)
                has_items = True
        if not has_items:
            invoice.delete()
            return render(request, "store/invoice_create.html", {
                "products": products,
                "error": "Select at least one product with a quantity > 0.",
            })
        return redirect("invoice_detail", pk=invoice.pk)
    return render(request, "store/invoice_create.html", {"products": products})


def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    return render(request, "store/invoice_detail.html", {"invoice": invoice})
