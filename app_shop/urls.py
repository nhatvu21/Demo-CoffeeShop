from django.urls import path
from app_shop.views import *
from app_shop.feeds import LatestProductFeed

app_name = 'app_shop'
urlpatterns = [
    path('', trang_chu, name='trang_chu'),
    path('gioi-thieu/', gioi_thieu, name='gioi_thieu'),
    path('tin-tuc/', tin_tuc, name='tin_tuc'),
    path('lien-he/', lien_he, name='lien_he'),
    path('danh-muc/<int:danh_muc_id>/', danh_muc, name='danh_muc'),
    path('dang-ky', dang_ky, name='dang_ky'),
    path('demo-dtl/', demo_dtl),
    path('product-feeds/', LatestProductFeed(), name='product_feeds')
]
 