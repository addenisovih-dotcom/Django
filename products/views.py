from decimal import Decimal, InvalidOperation

from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render

from .models import Product

ALLOWED_SORT_FIELDS = {
    "name": "name",
    "-name": "-name",
    "price": "price",
    "-price": "-price",
    "quantity": "quantity",
    "-quantity": "-quantity",
}


def _parse_price_param(request, param_name):
    raw_value = request.GET.get(param_name)
    if raw_value is None or raw_value == "":
        return None

    try:
        value = Decimal(raw_value.replace(",", "."))
    except InvalidOperation:
        raise ValueError(f"Invalid {param_name}: must be a number")

    if value.is_nan() or value.is_infinite() or value < 0:
        raise ValueError(f"Invalid {param_name}: must be non-negative")

    return value


def _render_products(request, queryset, *, page_title, is_available=False):
    search_query = request.GET.get("search", "").strip()
    if search_query:
        queryset = queryset.filter(name__icontains=search_query)

    try:
        min_price = _parse_price_param(request, "min_price")
        max_price = _parse_price_param(request, "max_price")
    except ValueError as exc:
        return HttpResponseBadRequest(str(exc))

    if min_price is not None and max_price is not None and min_price > max_price:
        return HttpResponseBadRequest("min_price cannot be greater than max_price")

    if min_price is not None:
        queryset = queryset.filter(price__gte=min_price)
    if max_price is not None:
        queryset = queryset.filter(price__lte=max_price)

    sort_param = request.GET.get("sort")
    if sort_param is not None and sort_param != "":
        order_by_field = ALLOWED_SORT_FIELDS.get(sort_param)
        if not order_by_field:
            return HttpResponseBadRequest(f"Invalid sort field: {sort_param}")
        queryset = queryset.order_by(order_by_field, "id")

    context = {
        "products": queryset,
        "page_title": page_title,
        "is_available": is_available,
        "search": search_query,
        "min_price": request.GET.get("min_price", ""),
        "max_price": request.GET.get("max_price", ""),
        "sort": sort_param or "",
    }
    return render(request, "products/index.html", context)


def index(request):
    queryset = Product.objects.all()
    return _render_products(
        request,
        queryset,
        page_title="Каталог товарів",
        is_available=False,
    )


def available(request):
    queryset = Product.objects.filter(quantity__gt=0)
    return _render_products(
        request,
        queryset,
        page_title="Товари в наявності",
        is_available=True,
    )


def detail(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    return render(request, "products/detail.html", {"product": product})


def catalog(request):
    return redirect("products:index")