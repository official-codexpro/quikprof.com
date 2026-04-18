from django import template
from store.models import Category

register = template.Library()

@register.filter
def get_category_by_slug(categories, slug):
    return categories.filter(slug=slug).first()

@register.filter
def slice_items(items, count):
    try:
        return items[:int(count)]
    except:
        return items

def _collect_category_ids(cat):
    ids = [cat.id]
    for child in cat.children.all():
        ids.extend(_collect_category_ids(child))
    return ids

@register.filter
def active_products(category):
    """Get active parent products for a category and all its subcategories"""
    from store.models import Product
    if not category:
        return Product.objects.none()
    all_ids = _collect_category_ids(category)
    return Product.objects.filter(
        is_active=True,
        parent_product__isnull=True,
        category__id__in=all_ids
    ).order_by('sort_order', '-created_at')
