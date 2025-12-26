from django.utils.deprecation import MiddlewareMixin
from django.shortcuts import render, redirect
from django.urls import reverse
from django.http import HttpResponseRedirect, HttpResponse
import re


class LoginCheckMiddleWare(MiddlewareMixin):
    
    def process_view(self, request, view_func, view_args, view_kwargs):
        modulename = view_func.__module__
        # print(modulename)
        user = request.user
        check_app = r"dashboard/app/*"
        check_skud = r"dashboard/skud/*"
        #Check whether the user is logged in or not
        if user.is_authenticated:
            if user.user_type.__str__() == "supervisor" or user.user_type.__str__() == "employee" or user.user_type.__str__() == "worker":
                if modulename == "dashboard.HodViews" or modulename == "dashboard.views" or modulename == "django.views.static" or modulename == "system.extra_code":
                    pass
                else:
                    return redirect("admin_home")
            else:
                return redirect("login")
        elif not user.is_authenticated and (re.search(check_app, request.path) or re.search(check_skud, request.path)):
            pass
        else:
            if request.path == '' or request.path == '/':
                return render(request, 'home/index_home.html',{})
            if request.path == reverse("login") or request.path == reverse("doLogin"):
                pass
            else:
                
                return redirect("login")
                # return redirect('home')
