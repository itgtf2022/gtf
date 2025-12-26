# from channels.auth import login, logout
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
import json
from dashboard.EmailBackEnd import EmailBackEnd
from dashboard.models import CustomUser, UserSKUD

def home(request):
    return redirect('login')

def loginPage(request):
    return render(request, 'login.html')

def doLogin(request):
    if request.method != "POST":
        return redirect('login')
        # return HttpResponse("<h2>Method Not Allowed</h2>")
    else:
        user = EmailBackEnd.authenticate(request, phone=request.POST.get('phone').replace("(","").replace(")","").replace("-","").replace(" ",""), username=request.POST.get('login'), password=request.POST.get('password'))
        if user != None:
            perms = True if ('dashboard' in user.user_permision or 'full' in user.user_permision) else False
            if not user.is_active or not perms or user.user_end_date:
                logout(request)
                messages.error(request, "Ограничен доступ!")
                return redirect('login')
            login(request, user)
            user_type = user.user_type.__str__()
            #return HttpResponse("Email: "+request.POST.get('email')+ " Password: "+request.POST.get('password'))
            if user_type == 'supervisor' or user_type == 'employee' or user_type == 'worker':
                return redirect('admin_home')
            else:
                messages.error(request, "Ошибка авторизации!")
                return redirect('login')
        else:
            messages.error(request, "Ошибка авторизации!")
            #return HttpResponseRedirect("/")
            return redirect('login')

def get_user_details(request):
    if request.user != None:
        return HttpResponse("User: "+request.user.email+" User Type: "+request.user.user_type)
    else:
        return HttpResponse("Please Login First")

def logout_user(request):
    if not request.user.is_authenticated:
        return redirect('login')
    logout(request)
    return redirect('login')
