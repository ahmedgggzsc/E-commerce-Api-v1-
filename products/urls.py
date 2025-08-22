from django.urls import path
from . import views

urlpatterns = [
    path('get_all_products/', views.product_list_api),
    path('get_single_product/<int:product_id>/',views.product_detail_api),
    path('delete_product/<int:product_id>',views.product_delete_api),
    path('update_product/<int:product_id>',views.update_product),
    path('create_product/',views.create_product),
]
