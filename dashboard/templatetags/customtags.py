from django import template
import json
import os
from pathlib import Path
from django.conf import settings
from django.utils.html import format_html, mark_safe

register = template.Library()

@register.filter(name='multiplication')
def multiplication(value, arg):
    return value*arg

@register.filter(name='tostring')
def tostring(value):
    return str(value)

@register.filter(name='jsonify')
def jsonify(data):
    if isinstance(data, dict):
        return data
    else:
        return json.loads(data)

@register.filter(name='get_item')
def get_item(value, key):
    return value.get(key)

@register.filter(name='get_packs')
def get_packs(value, key):
    pack = value.get(key)
    return pack[0]*pack[1]

@register.filter(name='count_packs')
def count_packs(value, key):
    result = value/key
    return round(result, 2)

@register.filter(name='before_new_line')
def before_new_line(value):
    return f"{value}\r\n"

@register.filter(name='replace_apos')
def replace_apos(value):
    return json.dumps(value)

@register.simple_tag(name='small_name')
def small_name(value):
    return f"{value.last_name} {value.first_name[0] if value.first_name else ''} {value.three_name[0] if value.three_name else ''}"

@register.simple_tag(name='count_big_small')
def count_big_small(value, arr, key):
    counts = 0
    packs = 0
    
    for k in arr:
        if k == key:
            counts = arr[k][0]
            packs = arr[k][1]
    full = counts*packs
    result_big = int(value/full)
    result_small = int(value/counts)
    return f"{result_big}п или {result_small}кор"

@register.simple_tag(name='count_order')
def count_order(value, arr, key):
    counts = 0
    packs = 0
    
    for k in arr:
        if k == key:
            counts = arr[k][0]
            packs = arr[k][1]
    full = counts*packs
    result_big = int(value/full)
    result_big_full = value - result_big*full
    result_small = int(result_big_full/counts)
    result_pach = value - (result_big*full + result_small*counts)
    pach = f"и {result_pach}пач" if result_pach else ""
    return f"{result_big}п и {result_small}кор {pach}"

@register.simple_tag(name='user_card')
def user_card(user,currUser,urlEdit,urlDel):
    view = "<div class='user-card"
    if not user.is_active or user.user_end_date:
        view += " negate"
    view += "'>"
    view += f"<h5>{user.last_name} {user.first_name} <strong class='type-user'>{user.user_type.name}</strong></h5>"
    view += "<div class='user-profile-table'>"
    view += "<div>"
    view += f"<img class='user-profile-pic' src='/media/{user.user_profile_pic}' />"
    view += "</div>"
    view += "<div>"
    view += f"<p>Отдел: {user.user_courses}</p>"
    view += f"<p>Должность: {user.user_jobtitle if user.user_jobtitle else ''}</p>"
    view += f"<p>Почта: {user.email}</p>"
    view += f"<p>Адрес: {user.user_address if user.user_address else ''}</p>"
    view += f"<p>Тел: {user.user_phone}</p>"
    view += f"<p>Оформлен(а) с: {user.user_start_date.strftime('%d.%m.%Y')}"
    if user.user_end_date:
        view += f" уволен(а) с: {user.user_end_date.strftime('%d.%m.%Y')}"
    view += "</p>"
    view += f"<p>Коммент: {user.user_comment if user.user_comment else ''}</p>"
    view += "</div>"
    view += "</div>"
    view += "<div class='btns'>"
    view += f"<a href='{urlEdit}' class='btn btn-success'>Изменить</a>"
    if currUser.is_staff:
        view += f"<a href='{urlDel}' class='btn btn-danger'>Удалить</a>"
    view += "</div>"
    view += "</div>"
    return format_html(view)

@register.simple_tag(name='checked_perm')
def checked_perm(perms,key):
    if key in perms:
        return True
    return False

@register.simple_tag(name='check_perm')
def check_perm(perms,key):
    if 'full' in perms:
        return True
    if key in perms:
        return True
    return False
