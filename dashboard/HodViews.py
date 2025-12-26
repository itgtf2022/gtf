from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.contrib import messages
from django.core.files.storage import FileSystemStorage #To upload Profile Picture
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.core import serializers
from django.conf import settings
import os, json
from uuid import uuid4
from dashboard.models import CustomUser, JobTittle, Subjects, PermisionUser, RolesUser, Courses,Tastes,TradeMarks,Packages, Orders, Customers, PlaneDay, Domain, MailUser, Alias, Codes, StatusOrders, PermisionGroups, UserSKUD
from dashboard.forms import DomainForm, MailUserForm, AliasForm
# Staffs,, Students, SessionYearModel, FeedBackStudent, FeedBackStaffs, LeaveReportStudent, LeaveReportStaff, Attendance, AttendanceReport, Planes
from django.db.models import Q
from django.core import serializers
from datetime import datetime, date
from pathlib import Path
from system.extra_code import permisions_user

def handle_uploaded_file(f,path, old=None):
    if old:
        handle_remove_file(old,path)
    if not os.path.exists(path):
        os.makedirs(path)
    with open(f"{path}{f.name}", "wb+") as destination:
        for chunk in f.chunks():
            destination.write(chunk)
    handle_remove_file(f.name,path)
def handle_remove_file(f,path):
    if os.path.exists(f"{path}{f}"):
        try:
            os.remove(f"{path}{f}")
        except Exception as e:
            print(e)

def randompassword(count):
	chars = "AaBbCcDdEeFfGgHhJjKkLlMmNnOoPpQqRrSsTtUuVvWwXxYyZz0123456789"
	from os import urandom
	return "".join(chars[c % len(chars)] for c in urandom(count))

def app(request,string):
	sessusername = request.session.get("sessusername",0)
	sessproject = request.session.get("sessproject",0)
	if sessusername == 0:
		request.session['sessusername']=f"{randompassword(15)}"
		sessusername=request.session['sessusername']
	if sessproject == 0:
		request.session['sessproject']={"projects":{}}
		sessproject = request.session['sessproject']
	else:
		sessproject = request.session['sessproject']
		context = {"my_projects":[sessproject['projects']]}
	return render(request,f"app/{string}.html")

@csrf_exempt
def skud_post(request):
    if request.method != "POST":
        return HttpResponse(status=402)
    else:
        list_post = json.loads(request.body)
        print(list_post)
        # for key, value in list_post:
        #     print(key)
        #     list_post[f"{key}"]=f"{value}"
        skud = UserSKUD.objects.create(params=list_post)
        skud.save()
        return JsonResponse(list_post,safe=False)

@permisions_user(['dashboard'])
def admin_home(request):
    # all_student_count = Students.objects.all().count()
    # subject_count = Subjects.objects.all().count()
    # course_count = JobTittle.objects.all().count()
    # staff_count = Staffs.objects.all().count()

    # # Total Subjects and students in Each Course
    # course_all = JobTittle.objects.all()
    # course_name_list = []
    # subject_count_list = []
    # student_count_list_in_course = []

    # for course in course_all:
    #     subjects = Subjects.objects.filter(course_id=course.id).count()
    #     students = Students.objects.filter(course_id=course.id).count()
    #     course_name_list.append(course.course_name)
    #     subject_count_list.append(subjects)
    #     student_count_list_in_course.append(students)
    
    # subject_all = Subjects.objects.all()
    # subject_list = []
    # student_count_list_in_subject = []
    # for subject in subject_all:
    #     course = JobTittle.objects.get(id=subject.course_id.id)
    #     student_count = Students.objects.filter(course_id=course.id).count()
    #     subject_list.append(subject.subject_name)
    #     student_count_list_in_subject.append(student_count)
    
    # # For Saffs
    # staff_attendance_present_list=[]
    # staff_attendance_leave_list=[]
    # staff_name_list=[]

    # staffs = Staffs.objects.all()
    # for staff in staffs:
    #     subject_ids = Subjects.objects.filter(staff_id=staff.admin.id)
    #     attendance = Attendance.objects.filter(subject_id__in=subject_ids).count()
    #     leaves = LeaveReportStaff.objects.filter(staff_id=staff.id, leave_status=1).count()
    #     staff_attendance_present_list.append(attendance)
    #     staff_attendance_leave_list.append(leaves)
    #     staff_name_list.append(staff.admin.first_name)

    # # For Students
    # student_attendance_present_list=[]
    # student_attendance_leave_list=[]
    # student_name_list=[]

    # students = Students.objects.all()
    # for student in students:
    #     attendance = AttendanceReport.objects.filter(student_id=student.id, status=True).count()
    #     absent = AttendanceReport.objects.filter(student_id=student.id, status=False).count()
    #     leaves = LeaveReportStudent.objects.filter(student_id=student.id, leave_status=1).count()
    #     student_attendance_present_list.append(attendance)
    #     student_attendance_leave_list.append(leaves+absent)
    #     student_name_list.append(student.admin.first_name)


    # context={
    #     "all_student_count": all_student_count,
    #     "subject_count": subject_count,
    #     "course_count": course_count,
    #     "staff_count": staff_count,
    #     "course_name_list": course_name_list,
    #     "subject_count_list": subject_count_list,
    #     "student_count_list_in_course": student_count_list_in_course,
    #     "subject_list": subject_list,
    #     "student_count_list_in_subject": student_count_list_in_subject,
    #     "staff_attendance_present_list": staff_attendance_present_list,
    #     "staff_attendance_leave_list": staff_attendance_leave_list,
    #     "staff_name_list": staff_name_list,
    #     "student_attendance_present_list": student_attendance_present_list,
    #     "student_attendance_leave_list": student_attendance_leave_list,
    #     "student_name_list": student_name_list,
    # }
    # return render(request, "hod_template/home_content.html", context)
	
    domains = Domain.objects.filter(active=True)
    users = MailUser.objects.filter(active=True)
    aliases = Alias.objects.filter(active=True)
    
    context = {
        'domains': domains,
        'users': users,
        'aliases': aliases,
    }
    return render(request, "hod_template/home_content.html", context)

#Email
@login_required
def create_domain(request):
    if request.method == 'POST':
        form = DomainForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('mail_dashboard')
    else:
        form = DomainForm()
    return render(request, 'mail/domain_form.html', {'form': form})

@login_required
def create_user(request):
    if request.method == 'POST':
        form = MailUserForm(request.POST)
        if form.is_valid():
            mail_user = form.save(commit=False)
            # Создаем пользователя Django если нужно
            if not mail_user.user:
                from django.contrib.auth.models import User
                username = mail_user.email.split('@')[0]
                user = User.objects.create_user(username=username, email=mail_user.email)
                mail_user.user = user
            mail_user.save()
            return redirect('mail_dashboard')
    else:
        form = MailUserForm()
    return render(request, 'mail/user_form.html', {'form': form})

@login_required
def create_alias(request):
    if request.method == 'POST':
        form = AliasForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('mail_dashboard')
    else:
        form = AliasForm()
    return render(request, 'mail/alias_form.html', {'form': form})

#Roles
@permisions_user(['full'])
def add_roles(request):
    return render(request, "hod_template/add_roles_template.html")

@permisions_user(['full'])
def add_roles_save(request):
    if request.method != "POST":
        messages.error(request, "Ошибка метода отправки ")
        return redirect('add_roles')
    else:
        name = request.POST.get('name')
        about = request.POST.get('about')
        key = request.POST.get('key')
        try:
            user = RolesUser.objects.create(name=name, about=about, key=key)
            user.save()
            messages.success(request, "Роль добавлена!")
            return redirect('add_roles')
        except Exception as e:
            messages.error(request, "Ошибка добавления роли!")
            print(e)
            return redirect('add_roles')

@permisions_user(['full'])
def manage_roles(request):
    roles = RolesUser.objects.all()
    context = {
        "roles": roles
    }
    return render(request, "hod_template/manage_roles_template.html", context)

@permisions_user(['full'])
def edit_roles(request, roles_id):
    roles = RolesUser.objects.get(id=roles_id)

    context = {
        "roles": roles,
        "id": roles_id
    }
    return render(request, "hod_template/edit_roles_template.html", context)

@permisions_user(['full'])
def edit_roles_save(request):
    if request.method != "POST":
        return HttpResponse("<h2>Метод не поддерживается</h2>")
    else:
        roles_id = request.POST.get('roles_id')
        name = request.POST.get('name')
        about = request.POST.get('about')
        key = request.POST.get('key')
        try:
            # INSERTING into Customuser Model
            roles = RolesUser.objects.get(id=roles_id)
            roles.name = name
            roles.about = about
            roles.key = key
            roles.save()
            

            messages.success(request, "Роль обновлена.")
            return redirect('/dashboard/edit_roles/'+str(roles_id))

        except Exception as e:
            messages.error(request, "Ошибка обновления.")
            print(e)
            return redirect('/dashboard/edit_roles/'+str(roles_id))

@permisions_user(['full'])
def delete_roles(request, roles_id):
    roles = RolesUser.objects.get(id=roles_id)
    try:
        roles.delete()
        messages.success(request, "Роль удалена.")
        return redirect('manage_roles')
    except:
        messages.error(request, "Ошибка удаления роли.")
        return redirect('manage_roles')

# Permisions
@permisions_user(['full'])
def add_perm(request):
    return render(request, "hod_template/add_perm_template.html")

@permisions_user(['full'])
def add_perm_save(request):
    if request.method != "POST":
        messages.error(request, "Ошибка метода отправки ")
        return redirect('add_perm')
    else:
        name = request.POST.get('name')
        about = request.POST.get('about')
        key = request.POST.get('key')
        try:
            user = PermisionUser.objects.create(name=name, about=about, key=key)
            user.save()
            messages.success(request, "Разрешение добавлено!")
            return redirect('add_perm')
        except:
            messages.error(request, "Ошибка добавления разрешения!")
            return redirect('add_perm')

@permisions_user(['full'])
def manage_perm(request):
    perms = PermisionUser.objects.all()
    context = {
        "perms": perms
    }
    return render(request, "hod_template/manage_perm_template.html", context)

@permisions_user(['full'])
def edit_perm(request, perm_id):
    perms = PermisionUser.objects.get(id=perm_id)
    list_groups = list(PermisionGroups.objects.all())
    context = {
        "perms": perms,
        "id": perm_id,
        "list_groups":list_groups
    }
    return render(request, "hod_template/edit_perm_template.html", context)

@permisions_user(['full'])
def edit_perm_save(request):
    if request.method != "POST":
        return HttpResponse("<h2>Метод не поддерживается</h2>")
    else:
        perm_id = request.POST.get('perm_id')
        name = request.POST.get('name')
        groups = request.POST.get('groups')
        about = request.POST.get('about')
        key = request.POST.get('key')
        try:
            # INSERTING into Customuser Model
            perm = PermisionUser.objects.get(id=perm_id)
            perm.name = name
            perm.groups = PermisionGroups.objects.get(pk=groups)
            perm.about = about
            perm.key = key
            perm.save()
            

            messages.success(request, "Разрешение обновлено.")
            return redirect('/dashboard/edit_perm/'+str(perm_id))

        except Exception as e:
            messages.error(request, "Failed to Update Staff.")
            print(e)
            return redirect('/dashboard/edit_perm/'+str(perm_id))

@permisions_user(['full'])
def delete_perm(request, perm_id):
    perm = PermisionUser.objects.get(id=perm_id)
    try:
        perm.delete()
        messages.success(request, "Разрешение удалено.")
        return redirect('manage_perm')
    except:
        messages.error(request, "Ошибка удаления разрешения.")
        return redirect('manage_perm')

#JobTitle
@permisions_user(['users'])
def add_jobtitle(request):
    return render(request, "hod_template/add_course_template.html")

@permisions_user(['users'])
def add_jobtitle_save(request):
    if request.method != "POST":
        messages.error(request, "Invalid Method!")
        return redirect('add_jobtitle')
    else:
        jobtitle = request.POST.get('jobtitle')
        try:
            jobtitle_model = JobTittle(jobtitle_name=jobtitle)
            jobtitle_model.save()
            messages.success(request, "Course Added Successfully!")
            return redirect('add_jobtitle')
        except:
            messages.error(request, "Failed to Add Course!")
            return redirect('add_course')

@permisions_user(['users'])
def manage_jobtitle(request):
    jobtitles = JobTittle.objects.all()
    context = {
        "courses": jobtitles
    }
    return render(request, 'hod_template/manage_jobtitle_template.html', context)

@permisions_user(['users'])
def edit_jobtitle(request, jobtitle_id):
    jobtitle = JobTittle.objects.get(id=jobtitle_id)
    context = {
        "jobtitle": jobtitle,
        "id": jobtitle_id
    }
    return render(request, 'hod_template/edit_course_template.html', context)

@permisions_user(['users'])
def edit_jobtitle_save(request):
    if request.method != "POST":
        HttpResponse("Invalid Method")
    else:
        jobtitle_id = request.POST.get('jobtitle_id')
        jobtitle_name = request.POST.get('jobtitle')

        try:
            jobtitle = JobTittle.objects.get(id=jobtitle_id)
            jobtitle.jobtitle_name = jobtitle_name
            jobtitle.save()

            messages.success(request, "Course Updated Successfully.")
            return redirect('/dashboard/edit_course/'+jobtitle_id)

        except:
            messages.error(request, "Failed to Update Course.")
            return redirect('/dashboard/edit_course/'+jobtitle_id)

@permisions_user(['users'])
def delete_jobtitle(request, jobtitle_id):
    jobtitle = JobTittle.objects.get(id=jobtitle_id)
    try:
        jobtitle.delete()
        messages.success(request, "Course Deleted Successfully.")
        return redirect('manage_jobtitle')
    except:
        messages.error(request, "Failed to Delete Course.")
        return redirect('manage_jobtitle')

#Subject
@permisions_user(['users','production'])
def add_subject(request):
    courses = JobTittle.objects.all()
    staffs = CustomUser.objects.filter(user_type='2')
    context = {
        "courses": courses,
        "staffs": staffs
    }
    return render(request, 'hod_template/add_subject_template.html', context)

@permisions_user(['users','production'])
def add_subject_save(request):
    if request.method != "POST":
        messages.error(request, "Method Not Allowed!")
        return redirect('add_subject')
    else:
        subject_name = request.POST.get('subject')

        course_id = request.POST.get('course')
        course = JobTittle.objects.get(id=course_id)
        
        staff_id = request.POST.get('staff')
        staff = CustomUser.objects.get(id=staff_id)

        try:
            subject = Subjects(subject_name=subject_name, course_id=course, staff_id=staff)
            subject.save()
            messages.success(request, "Subject Added Successfully!")
            return redirect('add_subject')
        except:
            messages.error(request, "Failed to Add Subject!")
            return redirect('add_subject')

@permisions_user(['users','production'])
def manage_subject(request):
    subjects = Subjects.objects.all()
    context = {
        "subjects": subjects
    }
    return render(request, 'hod_template/manage_subject_template.html', context)

@permisions_user(['users','production'])
def edit_subject(request, subject_id):
    subject = Subjects.objects.get(id=subject_id)
    courses = JobTittle.objects.all()
    staffs = CustomUser.objects.filter(user_type='2')
    context = {
        "subject": subject,
        "courses": courses,
        "staffs": staffs,
        "id": subject_id
    }
    return render(request, 'hod_template/edit_subject_template.html', context)

@permisions_user(['users','production'])
def edit_subject_save(request):
    if request.method != "POST":
        HttpResponse("Invalid Method.")
    else:
        subject_id = request.POST.get('subject_id')
        subject_name = request.POST.get('subject')
        course_id = request.POST.get('course')
        staff_id = request.POST.get('staff')

        try:
            subject = Subjects.objects.get(id=subject_id)
            subject.subject_name = subject_name

            course = JobTittle.objects.get(id=course_id)
            subject.course_id = course

            staff = CustomUser.objects.get(id=staff_id)
            subject.staff_id = staff
            
            subject.save()

            messages.success(request, "Subject Updated Successfully.")
            # return redirect('/edit_subject/'+subject_id)
            return HttpResponseRedirect(reverse("edit_subject", kwargs={"subject_id":subject_id}))

        except:
            messages.error(request, "Failed to Update Subject.")
            return HttpResponseRedirect(reverse("edit_subject", kwargs={"subject_id":subject_id}))
            # return redirect('/edit_subject/'+subject_id)

@permisions_user(['users','production'])
def delete_subject(request, subject_id):
    subject = Subjects.objects.get(id=subject_id)
    try:
        subject.delete()
        messages.success(request, "Subject Deleted Successfully.")
        return redirect('manage_subject')
    except:
        messages.error(request, "Failed to Delete Subject.")
        return redirect('manage_subject')

#Courses
def add_course(request):
    return render(request, "hod_template/add_course_template.html")

def add_course_save(request):
    if request.method != "POST":
        messages.error(request, "Ошибка метода отправки ")
        return redirect('add_course')
    else:
        course_name = request.POST.get('name')
        try:
            course = Courses.objects.create(course_name=course_name)
            course.save()
            messages.success(request, "Роль добавлена!")
            return redirect('add_course')
        except Exception as e:
            messages.error(request, "Ошибка добавления роли!")
            print(e)
            return redirect('add_course')

def manage_course(request):
    course = Courses.objects.all()
    context = {
        "courses": course
    }
    return render(request, "hod_template/manage_course_template.html", context)

def edit_course(request, course_id):
    course = Courses.objects.get(id=course_id)

    context = {
        "course": course,
        "id": course_id
    }
    return render(request, "hod_template/edit_course_template.html", context)

def edit_course_save(request):
    if request.method != "POST":
        return HttpResponse("<h2>Метод не поддерживается</h2>")
    else:
        course_id = request.POST.get('course_id')
        course_name = request.POST.get('name')
        try:
            # INSERTING into Customuser Model
            course = Courses.objects.get(id=course_id)
            course.course_name = course_name
            course.save()
            

            messages.success(request, "Роль обновлена.")
            return redirect('/dashboard/edit_course/'+str(course_id))

        except Exception as e:
            messages.error(request, "Ошибка обновления.")
            print(e)
            return redirect('/dashboard/edit_course/'+str(course_id))

def delete_course(request, course_id):
    course = Courses.objects.get(id=course_id)
    try:
        course.delete()
        messages.success(request, "Роль удалена.")
        return redirect('manage_course')
    except:
        messages.error(request, "Ошибка удаления роли.")
        return redirect('manage_course')

#Tastes
def add_tastes(request):
    return render(request, "hod_template/add_tastes_template.html")

def add_tastes_save(request):
    if request.method != "POST":
        messages.error(request, "Ошибка метода отправки ")
        return redirect('add_tastes')
    else:
        tastes_name = request.POST.get('name')
        tastes_masses = request.POST.get('masses')
        try:
            tastes = Tastes.objects.create(name=tastes_name,masses = tastes_masses)
            tastes.save()
            messages.success(request, "Вкус добавлен!")
            return redirect('add_tastes')
        except Exception as e:
            messages.error(request, "Ошибка добавления вкуса!")
            print(e)
            return redirect('add_tastes')

def manage_tastes(request):
    tastes = Tastes.objects.all()
    context = {
        "tastes": tastes
    }
    return render(request, "hod_template/manage_tastes_template.html", context)

def edit_tastes(request, tastes_id):
    tastes = Tastes.objects.get(id=tastes_id)

    context = {
        "tastes": tastes,
        "id": tastes_id
    }
    return render(request, "hod_template/edit_tastes_template.html", context)

def edit_tastes_save(request):
    if request.method != "POST":
        return HttpResponse("<h2>Метод не поддерживается</h2>")
    else:
        tastes_id = request.POST.get('tastes_id')
        tastes_name = request.POST.get('name')
        tastes_masses = request.POST.get('masses')
        try:
            # INSERTING into Customuser Model
            tastes = Tastes.objects.get(id=tastes_id)
            tastes.name = tastes_name
            tastes.masses = tastes_masses
            tastes.save()
            

            messages.success(request, "Вкус обновлен.")
            return redirect('/dashboard/edit_tastes/'+str(tastes_id))

        except Exception as e:
            messages.error(request, "Ошибка обновления.")
            print(e)
            return redirect('/dashboard/edit_tastes/'+str(tastes_id))

def delete_tastes(request, tastes_id):
    tastes = Tastes.objects.get(id=tastes_id)
    try:
        tastes.delete()
        messages.success(request, "Вкус удален.")
        return redirect('manage_tastes')
    except:
        messages.error(request, "Ошибка удаления вкуса.")
        return redirect('manage_tastes')

#TM
def add_trademarks(request):
    return render(request, "hod_template/add_trademarks_template.html")

def add_trademarks_save(request):
    if request.method != "POST":
        messages.error(request, "Ошибка метода отправки ")
        return redirect('add_trademarks')
    else:
        trademarks_name = request.POST.get('name')
        trademarks_smallname = request.POST.get('smallname')
        trademarks_about = request.POST.get('about')
        try:
            trademarks = TradeMarks.objects.create(name=trademarks_name, small_name = trademarks_smallname, about=trademarks_about)
            trademarks.save()
            messages.success(request, "ТМ добавлена!")
            return redirect('add_trademarks')
        except Exception as e:
            messages.error(request, "Ошибка добавления ТМ!")
            print(e)
            return redirect('add_trademarks')

def manage_trademarks(request):
    trademarks = TradeMarks.objects.all()
    context = {
        "trademarks": trademarks
    }
    return render(request, "hod_template/manage_trademarks_template.html", context)

def edit_trademarks(request, trademarks_id):
    trademarks = TradeMarks.objects.get(id=trademarks_id)

    context = {
        "trademarks": trademarks,
        "id": trademarks_id
    }
    return render(request, "hod_template/edit_trademarks_template.html", context)

def edit_trademarks_save(request):
    if request.method != "POST":
        return HttpResponse("<h2>Метод не поддерживается</h2>")
    else:
        trademarks_id = request.POST.get('trademarks_id')
        trademarks_name = request.POST.get('name')
        trademarks_smallname = request.POST.get('smallname')
        trademarks_about = request.POST.get('about')
        try:
            # INSERTING into Customuser Model
            trademarks = TradeMarks.objects.get(id=trademarks_id)
            trademarks.name = trademarks_name
            trademarks.small_name = trademarks_smallname
            trademarks.about = trademarks_about
            trademarks.save()
            

            messages.success(request, "ТМ обновлена.")
            return redirect('/dashboard/edit_trademarks/'+str(trademarks_id))

        except Exception as e:
            messages.error(request, "Ошибка обновления.")
            print(e)
            return redirect('/dashboard/edit_trademarks/'+str(trademarks_id))

def delete_trademarks(request, trademarks_id):
    trademarks = TradeMarks.objects.get(id=trademarks_id)
    try:
        trademarks.delete()
        messages.success(request, "ТМ удалена.")
        return redirect('manage_trademarks')
    except:
        messages.error(request, "Ошибка удаления ТМ.")
        return redirect('manage_trademarks')

#Packages
def add_packages(request):
    trademarks = TradeMarks.objects.all()
    tastes = Tastes.objects.all()
    context = {
        "tastes":tastes,
        "trademarks": trademarks
    }
    return render(request, "hod_template/add_packages_template.html",context)

def add_packages_save(request):
    if request.method != "POST":
        messages.error(request, "Ошибка метода отправки ")
        return redirect('add_packages')
    else:
        packages_tastes = request.POST.get('tastes')
        packages_trademarks = request.POST.get('trademarks')
        packages_counts = request.POST.get('counts')
        packages_packs = request.POST.get('packs')
        
        try:
            packages = Packages.objects.create(tastes=Tastes.objects.get(pk=packages_tastes), trade_marks = TradeMarks.objects.get(pk=packages_trademarks), counts=packages_counts, packs=packages_packs)
            packages.save()
            messages.success(request, "Упаковка добавлена!")
            return redirect('add_packages')
        except Exception as e:
            messages.error(request, "Ошибка добавления упаковки!")
            print(e)
            return redirect('add_packages')

def manage_packages(request):
    # trademarks = TradeMarks.objects.all()
    # tastes = Tastes.objects.all()
    packages = Packages.objects.all()
    context = {
        "packages": packages
        # "tastes":tastes,
        # "trademarks": trademarks
    }
    return render(request, "hod_template/manage_packages_template.html", context)

def edit_packages(request, packages_id):
    trademarks = TradeMarks.objects.all()
    tastes = Tastes.objects.all()
    packages = Packages.objects.get(id=packages_id)

    context = {
        "packages": packages,
        "id": packages_id,
        "tastes":tastes,
        "trademarks": trademarks
    }
    return render(request, "hod_template/edit_packages_template.html", context)

def edit_packages_save(request):
    if request.method != "POST":
        return HttpResponse("<h2>Метод не поддерживается</h2>")
    else:
        packages_id = request.POST.get('packages_id')
        packages_tastes = int(request.POST.get('tastes'))
        packages_trademarks = int(request.POST.get('trademarks'))
        packages_counts = request.POST.get('counts')
        packages_packs = request.POST.get('packs')
        try:
            # INSERTING into Customuser Model
            packages = Packages.objects.get(id=packages_id)
            packages.tastes = Tastes.objects.get(pk=packages_tastes)
            packages.trade_marks = TradeMarks.objects.get(pk=packages_trademarks)
            packages.counts = packages_counts
            packages.packs = packages_packs
            packages.save()

            messages.success(request, "Упаковка обновлена.")
            return redirect('/dashboard/edit_packages/'+str(packages_id))

        except Exception as e:
            messages.error(request, "Ошибка обновления.")
            print(e)
            return redirect('/dashboard/edit_packages/'+str(packages_id))

def delete_packages(request, packages_id):
    packages = Packages.objects.get(id=packages_id)
    try:
        packages.delete()
        messages.success(request, "Упаковка удалена.")
        return redirect('manage_packages')
    except:
        messages.error(request, "Ошибка удаления упаковки.")
        return redirect('manage_packages')

#Orders
def add_orders(request):
    trademarks = list(TradeMarks.objects.all())
    customers = list(Customers.objects.all())
    
    list_customers_packages={}
    list_trademarks = {}
    for customer in customers:
        list_tm = Customers.objects.get(pk=customer.id).trade_marks.all()
        list_pckgs = {}
        for tm in list_tm:
            pack = Packages.objects.filter(trade_marks=tm).order_by("trade_marks")
            for p in pack:
                list_pckgs[p.id]=p.__str__()
        list_customers_packages[customer.id] = list_pckgs
    for tm in trademarks:
        list_trademarks[tm.id]=f"{tm.small_name} - {tm.name}"
    context = {
        "list_customers_packages":list_customers_packages,
        "list_trademarks": list_trademarks,
        "customers":customers
    }
    return render(request, "hod_template/add_orders_template.html",context)

def add_orders_save(request):
    if request.method != "POST":
        messages.error(request, "Ошибка метода отправки ")
        return redirect('add_orders')
    else:
        orders_numberorder = request.POST.get('numberorder')
        orders_datein = request.POST.get('datein')
        orders_dateout = request.POST.get('dateout')
        orders_customer = request.POST.get('customer')
        orders_comments = request.POST.get('comments')
        orders_packagesorder = request.POST.get('packagesorder')
        
        try:
            orders = Orders.objects.create(
                number_order=orders_numberorder,
                date_in=orders_datein,
                date_out=orders_dateout,
                customer=Customers.objects.get(pk=orders_customer),
                comments=orders_comments,
                packages_order=orders_packagesorder
                )
            orders.save()
            messages.success(request, "Упаковка добавлена!")
            return redirect('add_orders')
        except Exception as e:
            messages.error(request, "Ошибка добавления упаковки!")
            print(e)
            return redirect('add_orders')

def manage_orders(request):
    packages = list(Packages.objects.all())
    list_packages = {}
    list_big_small = {}
    for val in packages:
        list_packages[val.id] = f"{val.trade_marks} - {val.tastes}"
        list_big_small[val.id] = [val.counts, val.packs]
    # tastes = Tastes.objects.all()
    orders = list(Orders.objects.all())
    status_orders = StatusOrders.objects.all()
    list_codes = {}
    for order in orders:
        codes = Codes.objects.filter(Q(is_mark = True) & Q(orders = order.id)).all()
        if len(codes):
            for code in codes:
                if not f"{order.id}" in list_codes:
                    list_codes[f"{order.id}"]=[]
                list_codes[f"{order.id}"].append({"date_productions":code.date_productions.__str__(),"codes":code.code_big,"status":int(code.is_send),"date_send":code.date_send.__str__(),"package":code.packages.id,"count":code.counts})
    context = {
        "orders": orders,
        "list_packages":list_packages,
        "list_big_small": list_big_small,
        "status_orders":status_orders,
        "list_codes":list_codes
    }
    return render(request, "hod_template/manage_orders_template.html", context)

def edit_orders(request, orders_id):
    trademarks = list(TradeMarks.objects.all())
    customers = list(Customers.objects.all())
    orders = Orders.objects.get(pk=orders_id)
    list_customers_packages={}
    list_trademarks = {}
    for customer in customers:
        list_tm = Customers.objects.get(pk=customer.id).trade_marks.all()
        list_pckgs = {}
        for tm in list_tm:
            pack = Packages.objects.filter(trade_marks=tm).order_by("trade_marks")
            for p in pack:
                list_pckgs[p.id]=p.__str__()
        list_customers_packages[customer.id] = list_pckgs
    for tm in trademarks:
        list_trademarks[tm.id]=f"{tm.small_name} - {tm.name}"
    status_orders = StatusOrders.objects.all()
    context = {
        "list_customers_packages":list_customers_packages,
        "list_trademarks": list_trademarks,
        "customers":customers,
        "orders": orders,
        "id": orders_id,
        "status_orders":status_orders
    }
    return render(request, "hod_template/edit_orders_template.html", context)

def edit_orders_save(request):
    if request.method != "POST":
        return HttpResponse("<h2>Метод не поддерживается</h2>")
    else:
        orders_id = request.POST.get('orders_id')
        orders_numberorder = request.POST.get('numberorder')
        orders_datein = request.POST.get('datein')
        orders_dateout = request.POST.get('dateout')
        orders_customer = request.POST.get('customer')
        orders_comments = request.POST.get('comments')
        orders_statusorder = request.POST.get('statusorder')
        orders_packagesorder = request.POST.get('packagesorder')
        print(orders_statusorder)
        try:
            # INSERTING into Customuser Model
            orders = Orders.objects.get(id=orders_id)
            orders.customer=Customers.objects.get(pk=orders_customer)       
            orders.number_order=orders_numberorder
            orders.date_in=orders_datein
            orders.date_out=orders_dateout
            orders.comments=orders_comments
            orders.status_order = StatusOrders.objects.get(pk=orders_statusorder)
            orders.packages_order=orders_packagesorder
            orders.save(update_fields=[
                'customer',
                'number_order',
                'date_in',
                'date_out',
                'comments',
                'status_order',
                'packages_order'
            ])

            messages.success(request, "Заказ обновлен.")
            return redirect('/dashboard/edit_orders/'+str(orders_id))

        except Exception as e:
            messages.error(request, "Ошибка обновления.")
            print(e)
            return redirect('/dashboard/edit_orders/'+str(orders_id))

def delete_orders(request, orders_id):
    orders = Orders.objects.get(id=orders_id)
    try:
        orders.delete()
        messages.success(request, "Заказ удален.")
        return redirect('manage_orders')
    except:
        messages.error(request, "Ошибка удаления заказа.")
        return redirect('manage_orders')

#Customers
def add_customers(request):
    trademarks = TradeMarks.objects.all()
    #tastes = Tastes.objects.all()
    context = {
        #"tastes":tastes,
        "trademarks": trademarks
    }
    return render(request, "hod_template/add_customers_template.html",context)

def add_customers_save(request):
    if request.method != "POST":
        messages.error(request, "Ошибка метода отправки ")
        return redirect('add_customers')
    else:
        customers_name = request.POST.get('name')
        customers_smallname = request.POST.get('smallname')
        customers_inn = request.POST.get('inn')
        customers_address = request.POST.get('address')
        
        try:
            customers = Customers.objects.create(name = customers_name, small_name = customers_smallname, inn=customers_inn, address=customers_address)
            customers.save()
            tms = request.POST.getlist('trademarks') or None
            if tms:
                for tm in tms:
                    trademark = TradeMarks.objects.get(pk=tm)
                    trademark.customers_set.add(customers)
            if request.FILES and request.FILES["file"]:
                handle_uploaded_file(request.FILES["file"],f"{settings.BASE_DIR}/media/customers-profiles/")
                customers.profile_pic = f"customers-profiles/{request.FILES['file']}"
                customers.save()
            messages.success(request, "Заказчик добавлен!")
            return redirect('add_customers')
        except Exception as e:
            messages.error(request, "Ошибка добавления заказчика!")
            print(e)
            return redirect('add_customers')

def manage_customers(request):
    customers = Customers.objects.all()
    list_customers={}
    for customer in customers:
        list_c = Customers.objects.get(pk=customer.id).trade_marks.all()
        list_tm = []
        for c in list_c:
            list_tm.append(c.name)
        list_customers[customer.id] = list_tm
    # tastes = Tastes.objects.all()
    trademarks = TradeMarks.objects.all()
    context = {
        "trademarks": trademarks,
        "list_customers":list_customers,
        "customers": customers
    }
    return render(request, "hod_template/manage_customers_template.html", context)

def edit_customers(request, customers_id):
    trademarks = TradeMarks.objects.all()
    customers = Customers.objects.get(id=customers_id)
    tm_customer = customers.trade_marks.all()

    context = {
        "customers": customers,
        "id": customers_id,
        "tm_customer":tm_customer,
        "trademarks": trademarks
    }
    return render(request, "hod_template/edit_customers_template.html", context)

def edit_customers_save(request):
    if request.method != "POST":
        return HttpResponse("<h2>Метод не поддерживается</h2>")
    else:
        customers_id = request.POST.get('customers_id')
        customers_name = request.POST.get('name')
        customers_smallname = request.POST.get('smallname')
        customers_inn = request.POST.get('inn')
        customers_address = request.POST.get('address')
        try:
            # INSERTING into Customuser Model
            customers = Customers.objects.get(id=customers_id)
            customers.inn = customers_inn
            customers.address = customers_address
            customers.name = customers_name
            customers.small_name = customers_smallname
            customers.save()
            tms = request.POST.getlist('trademarks') or None
            trademarks = TradeMarks.objects.all()
            for tm in trademarks:
                tm.customers_set.remove(customers)
            if tms:
                for tm in tms:
                    trademark = TradeMarks.objects.get(pk=tm)
                    trademark.customers_set.add(customers)
            if request.FILES and request.FILES["file"]:
                file = request.FILES["file"]
                old = None
                if customers.profile_pic and (not customers.profile_pic == "no-photo.png"):
                    old = customers.profile_pic
                handle_uploaded_file(file,f"{settings.BASE_DIR}/media/customers-profiles/",old)
                file.name = f"customers-profiles/{file.name}"
                customers.profile_pic = file
                customers.save()
            messages.success(request, "Заказчик обновлен.")
            return redirect('/dashboard/edit_customers/'+str(customers_id))

        except Exception as e:
            messages.error(request, "Ошибка обновления.")
            print(f"exc:{e}")
            return redirect('/dashboard/edit_customers/'+str(customers_id))

def delete_customers(request, customers_id):
    customers = Customers.objects.get(id=customers_id)
    try:
        if customers.profile_pic and (not customers.profile_pic == "no-photo.png"):
            handle_remove_file(customers.profile_pic, f"{settings.BASE_DIR}/media/customers-profiles/")
        customers.delete()
        messages.success(request, "Заказчик удален.")
        return redirect('manage_customers')
    except Exception as e:
        messages.error(request, "Ошибка удаления заказчика.")
        print(e)
        return redirect('manage_customers')


def start_end_curMonth():
    from datetime import datetime, timedelta, date
    # 1. Получаем текущую дату
    current_date = datetime.now()
    # 2. Определяем начало месяца: заменяем день на 1
    start_of_month = current_date.replace(day=1)
    # 3. Определяем конец месяца:
    #    - Находим первый день следующего месяца
    next_month_start = start_of_month.replace(month=start_of_month.month + 1)
    #    - Обрабатываем случай, если текущий месяц — декабрь
    if start_of_month.month == 12:
        next_month_start = start_of_month.replace(year=start_of_month.year + 1, month=1)
    #    - Вычитаем один день, чтобы получить последний день текущего месяца
    end_of_month = next_month_start - timedelta(days=1)
    return (start_of_month,end_of_month,date.today())
    
#Plane
def manage_plane(request):
    packages = Packages.objects.all()
    list_packages = {}
    list_big_small = {}
    for pack in packages:
        list_packages[pack.id]=f"{pack.__str__()}"
        list_big_small[pack.id]=[pack.counts,pack.packs]
    orders = None
    customers = Customers.objects.all()
    status_orders = StatusOrders.objects.all()
    orders =  Orders.objects.filter( Q(status_order=1) | Q(status_order=2) ).all() 
    context = {
        "packages": packages,
        "list_packages":list_packages,
        "orders": orders,
        "customers": customers,
        "list_big_small":list_big_small,
        "status_orders":status_orders
    }
    return render(request, "hod_template/manage_plane_template.html",context)

def edit_plane(request):
    packages = Packages.objects.all()
    list_packages = {}
    list_big_small = {}
    for pack in packages:
        list_packages[pack.id]=f"{pack.__str__()}"
        list_big_small[pack.id]=[pack.counts,pack.packs]
    
    orders = None
    customers = Customers.objects.all()
    status_orders = StatusOrders.objects.all()    
    orders =  Orders.objects.filter( Q(status_order=1) | Q(status_order=2) ).all() 
    context = {
        "packages": packages,
        "list_packages":list_packages,
        "orders": orders,
        "customers": customers,
        "list_big_small":list_big_small,
        "status_orders":status_orders
    }
    return render(request, "hod_template/edit_plane_template.html", context)

def edit_plane_save(request):
    # if request.method != "POST":
    #     return HttpResponse("<h2>Метод не поддерживается</h2>")
    # else:
    #     course_id = request.POST.get('course_id')
    #     course_name = request.POST.get('name')
    #     try:
    #         # INSERTING into Customuser Model
    #         course = Courses.objects.get(id=course_id)
    #         course.course_name = course_name
    #         course.save()
            

    #         messages.success(request, "Роль обновлена.")
    #         return redirect('/dashboard/edit_course/'+str(course_id))

    #     except Exception as e:
    #         messages.error(request, "Ошибка обновления.")
    #         print(e)
    plane_id = request.POST.get('plane_id')
    return redirect('/dashboard/edit_plane/'+str(plane_id))

@csrf_exempt
def get_plane(request):
    list_planes = {}
    if request.method != "POST":
        return HttpResponse(status=402)
    else:
        req = json.loads(request.body)
        if 'startStr' in req.keys() and 'endStr' in req.keys():
            start = req['startStr'] .split("T")[0]
            end = req['endStr'].split("T")[0]
            planes = PlaneDay.objects.filter(date_plane__range=(start, end))
            list_planes = {}
            for plane in planes:
                # list_p = Planes.objects.get(pk=plane.id).plane_day.all()
                # for p in list_p:
                    start = 1
                    if len(str(plane.item)) < 2:
                        start = f"0{plane.item}:00:00"
                    else:
                        start = f"{plane.item}:00:00"
                    if f"{plane.date_plane}" not in list_planes:
                        list_planes[f"{plane.date_plane}"]=[]
                    list_planes[f"{plane.date_plane}"].append({
                        "item":plane.item,
                        "packages":f"{plane.packages}",
                        "packages_id":plane.packages.id,
                        "order":plane.orders.__str__() if plane.orders else 'Без заказа',
                        "order_id":plane.orders.id if plane.orders else 'not',
                        "counts_big":plane.counts_big,
                        "counts_small":plane.counts_small,
                        "counts_over_big":plane.counts_over_big,
                        "counts_over_small":plane.counts_over_big,
                        "is_over":plane.is_over,
                        "comments":f"{plane.comments}",
                        "number_part":f"{plane.number_part}",
                        "date_productions":f"{plane.date_productions}",
                        "number_line":plane.number_line,
                        #"key":f"{uuid4()}",
                        "title": f"{plane.packages}",
                        "start": f"{plane.date_plane}T{start}",
                        "id": plane.id
                        })
        else:
            list_planes = []
        return JsonResponse(list_planes)

@csrf_exempt
def add_plane(request):
    if request.method != "POST":
        return HttpResponse(status=402)
    else:
        req = json.loads(request.body)
        if 'data' in req.keys() and not req['data']['id']:
            if req['data']['orders'] == 'not' or req['data']['orders'] == None :
                req['data']['orders']=None
            else:
                req['data']['orders']=int(req['data']['orders'])
                #date_plane=datetime.fromisoformat(req['data']['date_plane']),
                #date_productions=datetime.fromisoformat(req['data']['date_productions']),
            plane = PlaneDay.objects.create(
                date_plane=datetime.fromisoformat(req['data']['date_plane']),
                item=req['data']['item'],
                packages=Packages.objects.get(pk=req['data']['packages']),
                counts_big=req['data']['counts_big'],
                counts_small=req['data']['counts_small'],
                orders=Orders.objects.get(pk=req['data']['orders']) if req['data']['orders'] else None,
                comments=req['data']['comments'],
                date_productions=datetime.fromisoformat(req['data']['date_productions']),
                number_part=req['data']['number_part'],
                number_line=req['data']['number_line'],
                ) if not PlaneDay.objects.filter( Q(date_plane=req['data']['date_productions']) & Q(packages=Packages.objects.get(pk=req['data']['packages'])) ).all() else {}
            
            plane_list = serializers.serialize("json", [plane])
            ind = len(plane_list) - 3
            plane_list = plane_list[:ind] + f',"order":"{plane.orders.__str__() if plane.orders else "Без заказа"}"' + plane_list[ind:]
            print(plane_list)
            #plane_list[0]['fields']['order']=plane.orders.__str__() if plane.orders else 'not'
            return JsonResponse(plane_list,safe=False)
        else:
            return HttpResponse(status=403)

@csrf_exempt
def upd_plane(request):
    if request.method != "POST":
        return HttpResponse(status=402)
    else:
        req = json.loads(request.body)
        if 'data' in req.keys():
            print(f"Order: {req['data']}")
            if req['data']['orders'] == None or req['data']['orders'] == 'not':
                req['data']['orders']=None
            else:
                req['data']['orders']=int(req['data']['orders'])
                #date_plane=datetime.fromisoformat(req['data']['date_plane']),
                #date_productions=datetime.fromisoformat(req['data']['date_productions']),
            plane = PlaneDay.objects.get(pk=int(req['data']['id']))
            plane.date_plane=datetime.fromisoformat(req['data']['date_plane'])
            plane.item=req['data']['item']
            plane.counts_big=req['data']['counts_big']
            plane.counts_small=req['data']['counts_small']
            plane.counts_over_big=req['data']['counts_over_big']
            plane.counts_over_small=req['data']['counts_over_small']
            plane.comments=req['data']['comments']
            plane.date_productions=datetime.fromisoformat(req['data']['date_productions'])
            plane.number_part=req['data']['number_part']
            plane.number_line=req['data']['number_line']
            plane.save(update_fields=['date_plane',
                                    'item',
                                    'counts_big',
                                    'counts_small',
                                    'counts_over_big',
                                    'counts_over_small',
                                    'comments',
                                    'date_productions',
                                    'number_part',
                                    'number_line',])
            
            plane_list = serializers.serialize("json", [plane])
            ind = len(plane_list) - 3
            plane_list = plane_list[:ind] + f',"order":"{plane.orders.__str__() if plane.orders else "Без заказа"}"' + plane_list[ind:]
            print(plane_list)
            return JsonResponse(plane_list,safe=False)
        else:
            return HttpResponse(status=403)

@csrf_exempt
def del_plane(request):  
    if request.method != "POST":
        return HttpResponse(status=402)
    else:
        req = json.loads(request.body)
        if 'plane_id' in req.keys():
            try:
                PlaneDay.objects.filter(pk=int(req['plane_id'])).delete()
                return JsonResponse({'status':"Ok"})
            except Exception as e:
                print(e)
                return HttpResponse(status=403)
        else:
            return HttpResponse(status=401)

@csrf_exempt
def get_status_orders(request):
    if request.method != "POST":
        return HttpResponse(status=402)
    else:
        req = json.loads(request.body)
        if 'status' in req.keys():
            list_orders = {}
            orders = Orders.objects.filter(status_order=StatusOrders.objects.get(pk=req['status'])).all() or None
            if orders:
                for order in orders:
                    list_orders[order.id]=order.__str__()
        else:
            list_orders = {}
    return JsonResponse(list_orders)

@csrf_exempt
def get_order(request):
    if request.method != "POST":
        return HttpResponse(status=402)
    else:
        req = json.loads(request.body)
        if 'order_id' in req.keys():
            order = Orders.objects.get(pk=req['order_id']) or None
            if order:
                planeday = PlaneDay.objects.filter(orders=order).all()
                order = serializers.serialize("json", [order])
                if planeday.count():
                    list_packs = {}
                    for plane in planeday:
                        if not plane.packages.__str__() in list_packs.keys():
                            list_packs[plane.packages.__str__()]={"big":0,"small":0,"big_over":0,"small_over":0}
                        list_packs[plane.packages.__str__()]['big']+=int(plane.counts_big)
                        list_packs[plane.packages.__str__()]['small']+=int(plane.counts_small)
                        list_packs[plane.packages.__str__()]['big_over']+=int(plane.counts_over_big)
                        list_packs[plane.packages.__str__()]['small_over']+=int(plane.counts_over_small)
                    plane_list = json.dumps(list_packs)
                    ind = len(order) - 3
                    order = order[:ind] + f',"info":{plane_list}' + order[ind:]
            
            else:
                order = {}
        else:
            order = {}
    return JsonResponse(order, safe=False)


#Code
@permisions_user(["codes"])
def manage_code(request):
    if request.method == "GET":
        if request.GET.get("dateadd"):
            codes = Codes.objects.filter(Q(date_add = request.GET.get("dateadd")))
        elif request.GET.get("dateprod"):
            codes = Codes.objects.filter(Q(date_productions = request.GET.get("dateprod")))
        elif request.GET.get("pack"):
            codes = Codes.objects.filter(packages =int(request.GET.get("pack")))
        elif request.GET.get("code"):
            print(f"Codes: {request.GET.get('code')}")
            codes = Codes.objects.filter(code_big = request.GET.get("code"))
        else:
            codes = Codes.objects.all()
    else:
        codes = Codes.objects.all()
    list_codes = {}
    for code in codes:
        if code.date_productions.strftime('%d.%m.%Y') not in list_codes:
            list_codes[code.date_productions.strftime('%d.%m.%Y')] =[]
        list_codes[code.date_productions.strftime('%d.%m.%Y')].append({
            "code_id":code.id,
            "code_packages":code.packages.__str__(),
            "code_packages_id":code.packages.id,
            "code_order":code.orders.__str__() if code.orders else None,
            "code_order_id":code.orders.id if code.orders else None,
            "code_counts":code.counts,
            "code_big":code.code_big,
            "code_small":code.code_small,
            "code_packages_codes":code.packages_codes.name,
            "code_date_productions":code.date_productions,
            "code_date_add":code.date_add,
            "code_is_send":code.is_send,
            "code_is_read":code.is_read,
            "code_is_mark":code.is_mark,
        })
        if not code.is_read:
            code.is_read = True
            code.save(update_fields=['is_read'])
    packages = Packages.objects.all()
    list_packages = {}
    list_big_small = {}
    for pack in packages:
        list_packages[pack.id]=pack.__str__()
        list_big_small[pack.id]=[pack.counts,pack.packs]
    orders = None
    orders =  Orders.objects.filter( Q(status_order=1) | Q(status_order=2) ).all() 
    status_orders = StatusOrders.objects.all()
    list_orders = {}
    for order in orders:
        list_orders[order.id]=order.__str__()
    context = {
        "codes": list_codes,
        "list_packages":list_packages,
        "orders": list_orders,
        "list_big_small":list_big_small,
        "status_orders":status_orders
    }
    return render(request, "hod_template/manage_code_template.html",context)

@permisions_user(["codes"])
def edit_code(request,code_id):
    packages = Packages.objects.all()
    list_packages = {}
    for pack in packages:
        list_packages[pack.id]=f"{pack.__str__()}"
    orders = None
    codes = Codes.objects.get(pk=code_id)
    list_packs = []
    file_path = Path(f"{settings.MEDIA_ROOT}/{codes.packages_codes.name}")
    if file_path.exists():
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                for line in file:
                    list_packs.append(line)
                file.close()
        except Exception as e:
            print(f"An error occurred: {e}")
    else:
        print(file_path.exists())
    orders =  Orders.objects.filter( Q(status_order=1) | Q(status_order=2) ).all() 
    status_orders = StatusOrders.objects.all()
    context = {
        "packages": packages,
        "list_packages":list_packages,
        "orders": orders,
        "codes": codes,
        "code_id":code_id,
        "list_packs":list_packs,
        "status_orders":status_orders
    }
    return render(request, "hod_template/edit_code_template.html", context)

@permisions_user(["codes"])
def edit_code_save(request):
    if request.method != "POST":
        return HttpResponse("<h2>Метод не поддерживается</h2>")
    else:
        code_id = request.POST.get('code_id')
        date_productions = request.POST.get('date_productions')
        code_big = request.POST.get('code_big')
        packages = request.POST.get('packages')
        orders = request.POST.get('orders')
        counts = request.POST.get('counts')
        code_small = request.POST.get('code_small')
        code_small_dict = []
        for c in code_small.split("\r\n"):
            if c:
                code_small_dict.append(c)
        packages_codes = request.POST.get('packages_codes')
        file_path = Path(f"{settings.MEDIA_ROOT}/codes/{request.POST.get('code_big')}.csv")
        
        try:
            with open(file_path, 'w', encoding='utf-8') as file:
                file.writelines(packages_codes.replace("\r",""))
                file.close()
            packages_codes = f"codes/{request.POST.get('code_big')}.csv"
        except Exception as e:
            messages.error(request, f"Ошибка сохранения файла.{e}")
            return redirect('/dashboard/edit_code/'+str(code_id))
        
        is_mark = True if request.POST.get('is_mark') else False
        is_read = True if request.POST.get('is_read') else False
        is_send = True if request.POST.get('is_send') else False
        date_send = None if not is_send else date.today()
        try:
            print(code_id,orders,packages)
            code = Codes.objects.get(pk=code_id)
            code.is_mark = is_mark
            code.is_read = is_read
            code.is_send = is_send
            code.date_send = date_send
            code.packages_codes = packages_codes
            code.code_big = code_big
            code.code_small = code_small_dict
            code.date_productions = date_productions
            code.orders = Orders.objects.get(pk=orders) if type(orders)==int else None
            code.counts = counts
            code.packages = Packages.objects.get(pk=packages)
            code.save(update_fields=[
                'is_mark',
                'is_read',
                'is_send',
                'date_send',
                'packages_codes',
                'code_big',
                'code_small',
                'date_productions',
                'orders',
                'counts',
                'packages'])
            messages.success(request, "Паллет обновлен.")
            return redirect('/dashboard/edit_code/'+str(code_id))

        except Exception as e:
            messages.error(request, f"Ошибка обновления: {e}")
            print(e)
    code_id = request.POST.get('code_id')
    return redirect('/dashboard/edit_code/'+str(code_id))

@permisions_user(["codes"])
@csrf_exempt
def suz_code(request):
    if request.method != "POST":
        return HttpResponse(status=402)
    else:
        pass

@permisions_user(["codes"])
@csrf_exempt
def order_code(request):
    if request.method != "POST":
        return HttpResponse(status=402)
    else:
        req = json.loads(request.body)
        if 'code_id' in req.keys() and 'orders' in req.keys():
            code = Codes.objects.get(pk=int(req['code_id']))
            code.orders = Orders.objects.get(pk=int(req['orders'])) if req['orders'] and not req['orders']=='not' else None
            code.save(update_fields=['orders'])
            return JsonResponse(json.dumps({"orders":f"{code.orders.__str__()}"}),safe=False)
        elif 'code_id' in req.keys() and 'suz' in req.keys():
            code = Codes.objects.get(pk=int(req['code_id']))
            code.is_mark=True
            code.save(update_fields=['is_mark'])
            return JsonResponse(json.dumps({"orders":f"{code.orders.__str__()}"}),safe=False)
        else:
            return HttpResponse(status=403)

# @csrf_exempt
# def get_order(request):
#     if request.method != "POST":
#         return HttpResponse(status=402)
#     else:
#         req = json.loads(request.body)
#         if req['order_id']:
#             order = Orders.objects.get(pk=req['order_id']) if Orders.objects.filter(pk=req['order_id']).all() else None
#             for key,value in order:
#                 print(f"{key}: {value}")
#             if order:
#                 return HttpResponse(status=200)
#             else:
#                 return HttpResponse(status=404)
#         else:
#             return HttpResponse(status=401)

@permisions_user(["codes"])
@csrf_exempt 
def check_code_big(request):
    code_big = request.POST.get("code_big")
    code_id = request.POST.get("code_id")
    code_obj = Codes.objects.filter(Q(code_big = code_big) & ~Q(id = code_id)).exists()
    if code_obj:
        return HttpResponse(True)
    else:
        return HttpResponse(False)


@permisions_user(["users"])
@csrf_exempt
def check_email_exist(request):
    email = request.POST.get("email")
    user_obj = CustomUser.objects.filter(email=email).exists()
    if user_obj:
        return HttpResponse(True)
    else:
        return HttpResponse(False)


@permisions_user(["users"])
@csrf_exempt
def check_username_exist(request):
    username = request.POST.get("username")
    user_obj = CustomUser.objects.filter(username=username).exists()
    if user_obj:
        return HttpResponse(True)
    else:
        return HttpResponse(False)

@permisions_user(["users"])
@csrf_exempt
def check_phone_exist(request):
    phone = request.POST.get("phone")
    user_obj = CustomUser.objects.filter(phone=phone).exists()
    if user_obj:
        return HttpResponse(True)
    else:
        return HttpResponse(False)

def admin_profile(request):
    user = CustomUser.objects.get(id=request.user.id)

    context={
        "user": user
    }
    return render(request, 'hod_template/admin_profile.html', context)


def admin_profile_update(request):
    if request.method != "POST":
        messages.error(request, "Ошибка метода!")
        return redirect('admin_profile')
    else:
        password = request.POST.get('password')

        try:
            customuser = CustomUser.objects.get(id=request.user.id)
            if password != None and password != "":
                customuser.set_password(password)
            customuser.save()
            messages.success(request, "Профиль обновлен")
            return redirect('admin_profile')
        except:
            messages.error(request, "Ошибка обновления профиля")
            return redirect('admin_profile')
    

#Пользователи, персонал и сотрудники
@permisions_user(["users"])
def add_pers(request):
    return render(request, "hod_template/add_pers_template.html")

@permisions_user(["users"])
def add_pers_save(request):
    if request.method != "POST":
        messages.error(request, "Ошибка метода!")
        return redirect('add_pers')
    else:
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        address = request.POST.get('address')

        try:
            user = CustomUser.objects.create_user(username=username, password=password, email=email, first_name=first_name, last_name=last_name, user_type=2)
            user.save()
            messages.success(request, "Сотрудник добавлен!")
            return redirect('add_pers')
        except:
            messages.error(request, "Ошибка добавления сотрудника!")
            return redirect('add_pers')

@permisions_user(["users"])
def manage_pers(request):
    pers = CustomUser.objects.all()
    context = {
        "pers": pers
    }
    return render(request, "hod_template/manage_pers_template.html", context)

@permisions_user(["users"])
def edit_pers(request, pers_id):
    pers = CustomUser.objects.get(pk=pers_id)
    list_perms = {}
    perms = PermisionUser.objects.all()
    for perm in perms:
        if not perm.groups.name in list_perms.keys():
            list_perms[perm.groups.name] = {}
            if not perm.id in list_perms[perm.groups.name].keys():
                list_perms[perm.groups.name][perm.id]={}
        list_perms[perm.groups.name][perm.id]={"name":f"{perm.name}","key":f"{perm.key}"}
    roles = list(RolesUser.objects.all())
    context = {
        "pers": pers,
        "id": pers_id,
        "list_types":roles,
        "list_perms":list_perms
    }
    return render(request, "hod_template/edit_pers_template.html", context)

@permisions_user(["users"])
def edit_pers_save(request):
    if request.method != "POST":
        return HttpResponse("<h2>Method Not Allowed</h2>")
    else:
        pers_id = request.POST.get('pers_id')
        username = request.POST.get('username')
        email = request.POST.get('email')
        user_phone = request.POST.get('user_phone')
        first_name = request.POST.get('first_name')
        three_name = request.POST.get('three_name')
        last_name = request.POST.get('last_name')
        address = request.POST.get('user_address')
        user_type = request.POST.get('user_type')
        password = request.POST.get('password')
        user_comment = request.POST.get('user_comment')
        user_permision = request.POST.get('user_permision')
        user_start_date = request.POST.get('user_start_date')
        user_end_date = request.POST.get('user_end_date')

        try:
            # INSERTING into Customuser Model
            user = CustomUser.objects.get(id=pers_id)
            user.user_type = RolesUser.objects.get(pk=user_type)
            user.first_name = first_name
            user.three_name = three_name
            user.last_name = last_name
            user.email = email
            user.user_phone = user_phone.replace("(","").replace(")","").replace("-","").replace(" ","")
            user.username = username
            user.user_address = address
            user.user_comment = user_comment
            user.user_start_date = user_start_date if not user_start_date == "" else date.today()
            user.user_end_date = user_end_date if not user_end_date == "" else None
            user.user_permision = json.loads(user_permision)
            if password != None and password != "":
                user.set_password(password)
            user.save()
            if request.FILES and request.FILES["file"]:
                file = request.FILES["file"]
                old = None
                if user.user_profile_pic and (not user.user_profile_pic == "employee-profiles/no-photo.png"):
                    old = user.user_profile_pic
                handle_uploaded_file(file,f"{settings.BASE_DIR}/media/",old)
                file.name = f"employee-profiles/{file.name}"
                user.user_profile_pic = file
                user.save()
            

            messages.success(request, "Сотрудник обновлен.")
            return redirect('/dashboard/edit_pers/'+pers_id)

        except Exception as e:
            print(e)
            messages.error(request, "Ошибка обновления.")
            return redirect('/dashboard/edit_pers/'+pers_id)

@permisions_user(["users"])
def delete_pers(request, pers_id):
    pers = CustomUser.objects.get(pk=pers_id)
    try:
        pers.delete()
        messages.success(request, "Сотрудник удален.")
        return redirect('manage_pers')
    except:
        messages.error(request, "Ошибка удаления.")
        return redirect('manage_pers')





# def manage_session(request):
#     session_years = SessionYearModel.objects.all()
#     context = {
#         "session_years": session_years
#     }
#     return render(request, "hod_template/manage_session_template.html", context)


# def add_session(request):
#     return render(request, "hod_template/add_session_template.html")


# def add_session_save(request):
#     if request.method != "POST":
#         messages.error(request, "Invalid Method")
#         return redirect('add_course')
#     else:
#         session_start_year = request.POST.get('session_start_year')
#         session_end_year = request.POST.get('session_end_year')

#         try:
#             sessionyear = SessionYearModel(session_start_year=session_start_year, session_end_year=session_end_year)
#             sessionyear.save()
#             messages.success(request, "Session Year added Successfully!")
#             return redirect("add_session")
#         except:
#             messages.error(request, "Failed to Add Session Year")
#             return redirect("add_session")


# def edit_session(request, session_id):
#     session_year = SessionYearModel.objects.get(id=session_id)
#     context = {
#         "session_year": session_year
#     }
#     return render(request, "hod_template/edit_session_template.html", context)


# def edit_session_save(request):
#     if request.method != "POST":
#         messages.error(request, "Invalid Method!")
#         return redirect('manage_session')
#     else:
#         session_id = request.POST.get('session_id')
#         session_start_year = request.POST.get('session_start_year')
#         session_end_year = request.POST.get('session_end_year')

#         try:
#             session_year = SessionYearModel.objects.get(id=session_id)
#             session_year.session_start_year = session_start_year
#             session_year.session_end_year = session_end_year
#             session_year.save()

#             messages.success(request, "Session Year Updated Successfully.")
#             return redirect('/dashboard/edit_session/'+session_id)
#         except:
#             messages.error(request, "Failed to Update Session Year.")
#             return redirect('/dashboard/edit_session/'+session_id)


# def delete_session(request, session_id):
#     session = SessionYearModel.objects.get(id=session_id)
#     try:
#         session.delete()
#         messages.success(request, "Session Deleted Successfully.")
#         return redirect('manage_session')
#     except:
#         messages.error(request, "Failed to Delete Session.")
#         return redirect('manage_session')


# def add_student(request):
#     form = AddStudentForm()
#     context = {
#         "form": form
#     }
#     return render(request, 'hod_template/add_student_template.html', context)




# def add_student_save(request):
#     if request.method != "POST":
#         messages.error(request, "Invalid Method")
#         return redirect('add_student')
#     else:
#         form = AddStudentForm(request.POST, request.FILES)

#         if form.is_valid():
#             first_name = form.cleaned_data['first_name']
#             last_name = form.cleaned_data['last_name']
#             username = form.cleaned_data['username']
#             email = form.cleaned_data['email']
#             password = form.cleaned_data['password']
#             address = form.cleaned_data['address']
#             #session_year_id = form.cleaned_data['session_year_id']
#             course_id = form.cleaned_data['course_id']
#             gender = form.cleaned_data['gender']

#             # Getting Profile Pic first
#             # First Check whether the file is selected or not
#             # Upload only if file is selected
#             if len(request.FILES) != 0:
#                 profile_pic = request.FILES['profile_pic']
#                 fs = FileSystemStorage()
#                 filename = fs.save(profile_pic.name, profile_pic)
#                 profile_pic_url = fs.url(filename)
#             else:
#                 profile_pic_url = None


#             try:
#                 user = CustomUser.objects.create_user(username=username, password=password, email=email, first_name=first_name, last_name=last_name, user_type=3)
#                 user.students.address = address

#                 course_obj = JobTittle.objects.get(id=course_id)
#                 user.students.course_id = course_obj

#                 # session_year_obj = SessionYearModel.objects.get(id=session_year_id)
#                 # user.students.session_year_id = session_year_obj

#                 user.students.gender = gender
#                 user.students.profile_pic = profile_pic_url
#                 user.save()
#                 messages.success(request, "Student Added Successfully!")
#                 return redirect('add_student')
#             except:
#                 messages.error(request, "Failed to Add Student!")
#                 return redirect('add_student')
#         else:
#             messages.error(request, f'Form not valid! {form.errors}')
#             return redirect('add_student')


# def manage_student(request):
#     students = Students.objects.all()
#     context = {
#         "students": students
#     }
#     return render(request, 'hod_template/manage_student_template.html', context)


# def edit_student(request, student_id):
#     # Adding Student ID into Session Variable
#     request.session['student_id'] = student_id

#     student = CustomUser.objects.get(id=student_id)
#     form = EditStudentForm()
#     # Filling the form with Data from Database
#     form.fields['email'].initial = student.email
#     form.fields['username'].initial = student.username
#     form.fields['first_name'].initial = student.first_name
#     form.fields['last_name'].initial = student.last_name
#     form.fields['address'].initial = student.user_address
#     #form.fields['course_id'].initial = student.course_id.id
#     form.fields['user_permision'].initial = student.user_permision
#     form.fields['gender'].initial = student.user_gender
#     #form.fields['session_year_id'].initial = student.session_year_id.id

#     context = {
#         "id": student_id,
#         "username": student.admin.username,
#         "form": form
#     }
#     return render(request, "hod_template/edit_student_template.html", context)


# def edit_student_save(request):
#     if request.method != "POST":
#         return HttpResponse("Invalid Method!")
#     else:
#         student_id = request.session.get('student_id')
#         if student_id == None:
#             return redirect('/dashboard/manage_student')

#         form = EditStudentForm(request.POST, request.FILES)
#         if form.is_valid():
#             email = form.cleaned_data['email']
#             username = form.cleaned_data['username']
#             first_name = form.cleaned_data['first_name']
#             last_name = form.cleaned_data['last_name']
#             address = form.cleaned_data['address']
#             course_id = form.cleaned_data['course_id']
#             gender = form.cleaned_data['gender']
#             session_year_id = form.cleaned_data['session_year_id']

#             # Getting Profile Pic first
#             # First Check whether the file is selected or not
#             # Upload only if file is selected
#             if len(request.FILES) != 0:
#                 profile_pic = request.FILES['profile_pic']
#                 fs = FileSystemStorage()
#                 filename = fs.save(profile_pic.name, profile_pic)
#                 profile_pic_url = fs.url(filename)
#             else:
#                 profile_pic_url = None

#             try:
#                 # First Update into Custom User Model
#                 user = CustomUser.objects.get(id=student_id)
#                 user.first_name = first_name
#                 user.last_name = last_name
#                 user.email = email
#                 user.username = username
#                 user.save()

#                 # Then Update Students Table
#                 student_model = Students.objects.get(admin=student_id)
#                 student_model.address = address

#                 course = JobTittle.objects.get(id=course_id)
#                 student_model.course_id = course

#                 session_year_obj = SessionYearModel.objects.get(id=session_year_id)
#                 student_model.session_year_id = session_year_obj

#                 student_model.gender = gender
#                 if profile_pic_url != None:
#                     student_model.profile_pic = profile_pic_url
#                 student_model.save()
#                 # Delete student_id SESSION after the data is updated
#                 del request.session['student_id']

#                 messages.success(request, "Student Updated Successfully!")
#                 return redirect('/dashboard/edit_student/'+student_id)
#             except:
#                 messages.success(request, "Failed to Uupdate Student.")
#                 return redirect('/dashboard/edit_student/'+student_id)
#         else:
#             return redirect('/dashboard/edit_student/'+student_id)


# def delete_student(request, student_id):
#     student = Students.objects.get(admin=student_id)
#     try:
#         student.delete()
#         messages.success(request, "Student Deleted Successfully.")
#         return redirect('manage_student')
#     except:
#         messages.error(request, "Failed to Delete Student.")
#         return redirect('manage_student')




# def student_feedback_message(request):
#     feedbacks = FeedBackStudent.objects.all()
#     context = {
#         "feedbacks": feedbacks
#     }
#     return render(request, 'hod_template/student_feedback_template.html', context)


# @csrf_exempt
# def student_feedback_message_reply(request):
#     feedback_id = request.POST.get('id')
#     feedback_reply = request.POST.get('reply')

#     try:
#         feedback = FeedBackStudent.objects.get(id=feedback_id)
#         feedback.feedback_reply = feedback_reply
#         feedback.save()
#         return HttpResponse("True")

#     except:
#         return HttpResponse("False")


# def staff_feedback_message(request):
#     feedbacks = FeedBackStaffs.objects.all()
#     context = {
#         "feedbacks": feedbacks
#     }
#     return render(request, 'hod_template/staff_feedback_template.html', context)


# @csrf_exempt
# def staff_feedback_message_reply(request):
#     feedback_id = request.POST.get('id')
#     feedback_reply = request.POST.get('reply')

#     try:
#         feedback = FeedBackStaffs.objects.get(id=feedback_id)
#         feedback.feedback_reply = feedback_reply
#         feedback.save()
#         return HttpResponse("True")

#     except:
#         return HttpResponse("False")


# def student_leave_view(request):
#     leaves = LeaveReportStudent.objects.all()
#     context = {
#         "leaves": leaves
#     }
#     return render(request, 'hod_template/student_leave_view.html', context)

# def student_leave_approve(request, leave_id):
#     leave = LeaveReportStudent.objects.get(id=leave_id)
#     leave.leave_status = 1
#     leave.save()
#     return redirect('student_leave_view')


# def student_leave_reject(request, leave_id):
#     leave = LeaveReportStudent.objects.get(id=leave_id)
#     leave.leave_status = 2
#     leave.save()
#     return redirect('student_leave_view')


# def staff_leave_view(request):
#     leaves = LeaveReportStaff.objects.all()
#     context = {
#         "leaves": leaves
#     }
#     return render(request, 'hod_template/staff_leave_view.html', context)


# def staff_leave_approve(request, leave_id):
#     leave = LeaveReportStaff.objects.get(id=leave_id)
#     leave.leave_status = 1
#     leave.save()
#     return redirect('staff_leave_view')


# def staff_leave_reject(request, leave_id):
#     leave = LeaveReportStaff.objects.get(id=leave_id)
#     leave.leave_status = 2
#     leave.save()
#     return redirect('staff_leave_view')


# def admin_view_attendance(request):
#     subjects = Subjects.objects.all()
#     session_years = SessionYearModel.objects.all()
#     context = {
#         "subjects": subjects,
#         "session_years": session_years
#     }
#     return render(request, "hod_template/admin_view_attendance.html", context)


# @csrf_exempt
# def admin_get_attendance_dates(request):
#     # Getting Values from Ajax POST 'Fetch Student'
#     subject_id = request.POST.get("subject")
#     session_year = request.POST.get("session_year_id")

#     # Students enroll to Course, Course has Subjects
#     # Getting all data from subject model based on subject_id
#     subject_model = Subjects.objects.get(id=subject_id)

#     session_model = SessionYearModel.objects.get(id=session_year)

#     # students = Students.objects.filter(course_id=subject_model.course_id, session_year_id=session_model)
#     attendance = Attendance.objects.filter(subject_id=subject_model, session_year_id=session_model)

#     # Only Passing Student Id and Student Name Only
#     list_data = []

#     for attendance_single in attendance:
#         data_small={"id":attendance_single.id, "attendance_date":str(attendance_single.attendance_date), "session_year_id":attendance_single.session_year_id.id}
#         list_data.append(data_small)

#     return JsonResponse(json.dumps(list_data), content_type="application/json", safe=False)


# @csrf_exempt
# def admin_get_attendance_student(request):
#     # Getting Values from Ajax POST 'Fetch Student'
#     attendance_date = request.POST.get('attendance_date')
#     attendance = Attendance.objects.get(id=attendance_date)

#     attendance_data = AttendanceReport.objects.filter(attendance_id=attendance)
#     # Only Passing Student Id and Student Name Only
#     list_data = []

#     for student in attendance_data:
#         data_small={"id":student.student_id.admin.id, "name":student.student_id.admin.first_name+" "+student.student_id.admin.last_name, "status":student.status}
#         list_data.append(data_small)

#     return JsonResponse(json.dumps(list_data), content_type="application/json", safe=False)




# def staff_profile(request):
#     pass


# def student_profile(request):
#     pass



