from django.contrib.syndication.views import Feed
from app_shop.models import Product


class LatestProductFeed(Feed):
    title = 'Sản phẩm mới nhất'
    link = '/rss/'
    description = 'Sản phẩm mới nhất trên trang web của chúng tôi'

    def items(self, item):
        return Product.objects.order_by('-published_date')[:20]
    
    def item_name(self, item):
        return item.name
    
    def item_description(self, item):
        return item.description
    
    def item_link(self, item):
        return item.get_absolute_url()