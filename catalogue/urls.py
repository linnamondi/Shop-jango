from django.urls import path
from .views import List_Products,product_detail,create_product,cart_details,add_to_cart,remove_from_cart
urlpatterns=[
    path("products/", List_Products, name="product_list"),
    path("products/<int:id>", product_detail, name="product_detail"),
    path("products/upload/", create_product, name="create_product"),
    path('cart/', cart_details, name='cart_details'),
    path('cart/add/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/',remove_from_cart, name='remove_from_cart'),

    
]


