from django.http import JsonResponse
from api.serializers import ProductSerializer,OrderSerializer,ProductInfoSerializer
from api.models import Product,Order,OrderItem
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db.models import Max
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated,IsAdminUser,AllowAny
from rest_framework.views import APIView
from .filters import ProductFilter

class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filterset_class = ProductFilter

    def get_permissions(self):
         self.permission_classes=[AllowAny]
         if self.request.method == 'POST':
              self.permission_classes=[IsAdminUser]
         return super().get_permissions()

class ProductCreateAPIView(generics.CreateAPIView):
    model = Product
    serializer_class = ProductSerializer

    def create(self,request,*args,**kwargs):
         return super().create(request,*args,**kwargs)


# @api_view(['GET'])
# def product_list(request):
#     products = Product.objects.all()
#     serializer = ProductSerializer(products, many=True)
#     return Response(serializer.data)


# @api_view(['GET'])
# def product_detail(request,pk):
#     product = get_object_or_404(Product, pk=pk)
#     serializer = ProductSerializer(product, many=False)
#     return Response(serializer.data)

class ProductDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field='pk'
    def get_permissions(self):
            self.permission_classes=[AllowAny]
            if self.request.method in ['PUT','PATCH','DELETE']:
                self.permission_classes=[IsAdminUser]
            return super().get_permissions()



# @api_view(['GET'])
# def order_list(request):
#     orders = Order.objects.prefetch_related('items__product')
#     serializer = OrderSerializer(orders, many=True)
#     return Response(serializer.data)

class OrderListAPIView(generics.ListAPIView):
    queryset = Order.objects.prefetch_related('items__product')
    serializer_class = OrderSerializer

class UserOrderListAPIView(generics.ListAPIView):
    queryset = Order.objects.prefetch_related('items__product')
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user 
        qs = super().get_queryset()
        return qs.filter(user = user)



class ProductInfoAPIView(APIView):
    def get(self,request):
            products = Product.objects.all()
            serializer = ProductInfoSerializer({
                'products':products,
                'count':len(products),
                'max_price':products.aggregate(max_price=Max('price'))['max_price']
            })
            return Response(serializer.data)