from django import template
import re

register = template.Library()

@register.filter(name='remove_html_tags')
def remove_html_tags(value):
    return re.sub(r'<[^>]*?>', '', value)