"""
The admin is the back office: every registered model gets list, search, add, change and delete
screens — with no code written for the screens themselves. Register a model; Django builds the pages.

The options worth knowing this week:
  list_display   the columns of the list page
  list_filter    the filters in the right-hand sidebar
  search_fields  the search box ("coffee__coffee" searches through the foreign key)
  list_editable  columns that can be changed on the list page itself
  ordering       default sort
  inlines        child rows edited on the parent's page (Part 2: an order's lines on the order)

Week 6 lab: Coffee and Product. Part 2: register the other nine the same way.
"""

from django.contrib import admin

from .models import Coffee, Product


@admin.register(Coffee)
class CoffeeAdmin(admin.ModelAdmin):
    list_display = ("coffee", "origin", "roast_level", "supplier", "green_lbs_on_hand", "last_green_delivery")
    list_filter = ("roast_level", "supplier")
    search_fields = ("coffee", "origin")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("sku", "product_name", "coffee", "size", "retail_price", "wholesale_price", "active")
    list_filter = ("active", "size", "coffee__roast_level")
    search_fields = ("sku", "product_name", "coffee__coffee")
    list_editable = ("active",)            # the owner takes a product off the catalog from the list page
    ordering = ("sku",)


# Part 2 — the pattern for the rest. For example:
#
# class OrderLineInline(admin.TabularInline):      # the order's lines, on the order's page:
#     model = OrderLine                            # the paper order form, as a screen
#     extra = 0
#
# @admin.register(SalesOrder)
# class SalesOrderAdmin(admin.ModelAdmin):
#     list_display = ("order_no", "order_date", "customer", "status", "taken_by")
#     list_filter = ("status", "taken_by")
#     search_fields = ("order_no", "customer__customer_name")
#     date_hierarchy = "order_date"
#     inlines = [OrderLineInline]
#
# A plain `admin.site.register(Employee)` is enough to get screens; the options above make them usable.
