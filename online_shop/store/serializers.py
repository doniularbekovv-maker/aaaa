from .models import *
from rest_framework import serializers


class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileRevivewSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']


class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class SubCategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = '__all__'


class ProductImageSerializers(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['image']




class ProductListSerializers(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    product_photos = ProductImageSerializers(read_only=True, many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'product_name', 'product_photos', 'price',
                  'product_type', 'get_avg_rating','get_count_people',
                  'created_date']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()


class ReviewSerializers(serializers.ModelSerializer):
    created_date = serializers.DateField(format('%d-%m-%Y %H:%M'))
    user = UserProfileRevivewSerializers()

    class Meta:
        model = Review
        fields = ['user', 'stars', 'text', 'created_date']

class ProductDetailSerializers(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    subcategory = SubCategorySerializers()
    product_photos = ProductImageSerializers(many=True, read_only=True)
    product_reviews = ReviewSerializers(many=True, read_only=True)


    class Meta:
        model = Product
        fields = ['product_name','subcategory', 'price','article_number',
                  'product_type', 'video', 'product_photos','description',
                  'created_date', 'product_reviews']




class CartSerializers(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'


class CartItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'