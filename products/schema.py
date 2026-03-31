import graphene
from graphene_django import DjangoObjectType
from .models import Product

class ProductType(DjangoObjectType):
    class Meta:
        model = Product
        fields = ("id", "name", "price", "market", "image_url", "link", "category")

class Query(graphene.ObjectType):
    all_products = graphene.List(ProductType)
    search_products = graphene.List(
        ProductType, 
        search=graphene.String(),
        category=graphene.String(),
        min_price=graphene.Float(),
        max_price=graphene.Float(),
        markets=graphene.List(graphene.String),
        sort_by=graphene.String()
    )

    def resolve_all_products(root, info):
        return Product.objects.all()

    def resolve_search_products(root, info, search=None, category=None, min_price=None, max_price=None, markets=None, sort_by=None):
        # Fail-Safe Search Tracking
        if search:
            try:
                from .models import UserSearch
                user = info.context.user if info.context.user.is_authenticated else None
                UserSearch.objects.create(query=search, user=user)
            except Exception as e:
                print(f"Tracking Error (Ignored): {e}")

        products = Product.objects.all()
        
        if search:
            products = products.filter(name__icontains=search)
        
        if category:
            products = products.filter(category__iexact=category)

        if min_price is not None:
            products = products.filter(price__gte=min_price)
        
        if max_price is not None:
            products = products.filter(price__lte=max_price)

        if markets:
            products = products.filter(market__in=markets)

        # Sorting Logic
        if sort_by == 'price_asc':
            products = products.order_by('price')
        elif sort_by == 'price_desc':
            products = products.order_by('-price')
        
        print(f"Found {products.count()} products")
        return products
