from django.shortcuts import HttpResponse,redirect,render
from django.contrib import messages
from django.contrib.auth import logout

def allowed_users(allowed_role = []):
    def normal_function(view_function):
        def warper_function(request, *args, **kwargs):
            # print("Successfully custom decorator working")
            # print("ROLE --->> ", allowed_role)
            profile = request.user.profile 
            if profile.details_filled:
                if profile.is_approved:
                    if request.user.role in allowed_role:
                        return view_function(request, *args, **kwargs)
            
                    else:
                        return HttpResponse("WHO ARE YOU ? Not authorized person.")
                else:
                    return render(request,"pages/waiting.html")
            else:
                return redirect("last_step_of_register")                    

        return warper_function
    return normal_function


def permisions_user(allowed_role=[]):
    def normal_function(view_function):
        def warper_function(request, *args, **kwargs):
            perms = request.user.user_permision
            print(f"Perms: {perms}, Allowed: {allowed_role}")
            if 'full' in perms:
                return view_function(request, *args, **kwargs)
            if not request.user.is_active or not 'dashboard' in perms or request.user.user_end_date:
                messages.error(request, "Вам ограничен доступ в панель")
                logout(request)
                redirect("login")
            for role in allowed_role:
                print(role,perms,role in perms)
                if role in perms:
                    return view_function(request, *args, **kwargs)
            else:
                messages.error(request, "Вам ограничен доступ к этому разделу")
                return redirect("admin_home")                    
            return view_function(request, *args, **kwargs)
        return warper_function
    return normal_function
