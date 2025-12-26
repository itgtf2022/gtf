from django import template
register = template.Library()

@register.filter(name='format_phone')
def format_phone(number_obj):
    if number_obj:
        # Assuming number_obj is a PhoneNumber object from django-phonenumber-field
        return number_obj.as_national # or .as_international, .as_e164
    return ""