from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.db.models import Q
import re



class EmailBackEnd(ModelBackend):
    def authenticate(self, phone=None, username=None, password=None, **kwargs):
        UserModel = get_user_model()
        pattern = r"^+7*"
        user = None
        try:
            if username:
                user = UserModel.objects.get(username=username) or None
            elif phone and re.search(pattern,phone):
                user = UserModel.objects.get(user_phone=phone) or None
        except Exception as e:
            # print("e:" + e)
            return None
        else:
            if user and user.check_password(password):
                return user
        return None