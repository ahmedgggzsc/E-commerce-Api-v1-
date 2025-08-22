import json
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

from django.http import JsonResponse
from .models import Product

def product_list_api(request):
    if request.method == "GET":
        products = Product.objects.all()
        data = []
        for p in products:
            data.append({
                'name': p.name,
                'description': p.description,
                'price': str(p.price),  
                'image_name': p.image_name,
                'created_at': p.created_at.strftime("%Y-%m-%d %H:%M:%S")
            })
        return JsonResponse(data, safe=False)



def product_detail_api(request, product_id):
    if request.method == "GET":
        try:
            # جلب المنتج حسب id
            p = Product.objects.get(id=product_id)
            data = {
                'name': p.name,
                'description': p.description,
                'price': str(p.price),
                'image_name': p.image_name,
                'created_at': p.created_at.strftime("%Y-%m-%d %H:%M:%S")
            }
            return JsonResponse(data)
        except Product.DoesNotExist:
            return HttpResponse("Product not found", status=404)

@csrf_exempt
def product_delete_api(request, product_id):
    if request.method == "DELETE":
        try:
            product = Product.objects.get(id=product_id)
            product.delete()  # حذف المنتج
            return JsonResponse({'message': 'Product deleted successfully'})
        except Product.DoesNotExist:
            return HttpResponse("Product not found", status=404)
    else:
        return HttpResponse("Method not allowed", status=405)


# ===== CREATE product =====
@csrf_exempt
def create_product(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            product = Product.objects.create(
                name=data.get('name'),
                description=data.get('description'),
                price=data.get('price'),
                image_name=data.get('image_name')
            )
            return JsonResponse({
                'message': 'Product created successfully',
                'product_id': product.id
            })
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    else:
        return JsonResponse({'error': 'Method not allowed'}, status=405)

# ===== UPDATE product =====
@csrf_exempt
def update_product(request, product_id):
    if request.method == "PUT":
        try:
            product = Product.objects.get(id=product_id)
            data = json.loads(request.body)
            product.name = data.get('name', product.name)
            product.description = data.get('description', product.description)
            product.price = data.get('price', product.price)
            product.image_name = data.get('image_name', product.image_name)
            product.save()
            return JsonResponse({'message': 'Product updated successfully'})
        except Product.DoesNotExist:
            return JsonResponse({'error': 'Product not found'}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    else:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
