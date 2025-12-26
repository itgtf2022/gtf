from django.contrib.auth.models import AbstractUser,User
from django.db import models
from django.db.models.signals import post_save,pre_save
from django.dispatch import receiver
from datetime import date
from transliterate import translit
from django.conf import settings
import uuid
# from phonenumber_field.modelfields import PhoneNumberField
#EMAIL
from django.db import models

# Отдел
class Courses(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    course_name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.course_name

    class Meta:
        ordering = ('course_name',)

# Разрешения, доступ
class PermisionGroups(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    name = models.CharField(max_length=128,verbose_name="Название")
    def __str__(self):
        return self.name
    class Meta:
        ordering = ('id',)

class PermisionUser(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    name = models.CharField(max_length=128,verbose_name="Название")
    about = models.TextField(default="",null=True,blank=True)
    key = models.CharField(max_length=254,default=translit(str(name.value_from_object), "ru"))
    groups = models.ForeignKey(PermisionGroups,on_delete=models.CASCADE,null=True,default=1)

    class Meta:
        ordering = ('groups','id',)
# Роль пользователя
class RolesUser(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    name = models.CharField(max_length=128,verbose_name="Название")
    about = models.TextField(null=True)
    key = models.CharField(max_length=254,default=translit(str(name.value_from_object), "ru"))
    
    class Meta:
        ordering = ('id',)
    def __str__(self):
        return self.key

# Должности
class JobTittle(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    jobtitle = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ('jobtitle',)
    def __str__(self):
        return self.jobtitle

gender_type = (("Муж.","Мужской"),("Жен.","Женский"))
# Overriding the Default Django Auth User and adding One More Field (user_type)
class CustomUser(AbstractUser):
    three_name = models.CharField(max_length=126,blank=True,null=True,default="")
    user_phone = models.CharField(null=True,default="",unique=True,blank=True)
    user_type = models.ForeignKey(RolesUser,default=3,on_delete=models.CASCADE)
    user_jobtitle = models.ForeignKey(JobTittle, on_delete=models.CASCADE,verbose_name="Должность",null=True)
    user_courses = models.ForeignKey(Courses, on_delete=models.CASCADE,verbose_name="Отдел",null=True)
    #user_permision = models.ManyToManyField(PermisionUser,verbose_name="Разрешения",null=True)
    user_permision = models.JSONField(default=[],verbose_name="Разрешения",null=True,blank=True)
    user_comment = models.TextField(default="",null=True,blank=True)
    user_start_date = models.DateField(null=True,default=date.today())
    user_end_date = models.DateField(null=True)
    user_gender = models.CharField(max_length=50,choices=gender_type,default="Муж.")
    user_profile_pic = models.FileField(null=True, default="no-photo.png",upload_to='employee-profiles/')
    user_address = models.TextField(default="",null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ('is_active','user_type','last_name')

# Объекты предприятия
class Subjects(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    subject_name = models.CharField(max_length=255)
    #course_id = models.ForeignKey(JobTittle, on_delete=models.CASCADE, default=1) #need to give defauult course
    staff_id = models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    delete_at = models.DateTimeField(null=True)

    class Meta:
        ordering = ('subject_name',)
#ТМ
class TradeMarks(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    name = models.CharField(max_length=128)
    small_name = models.CharField(max_length=254)
    about = models.TextField(default="",null=True,blank=True)

    def __str__(self):
        return f"{self.small_name}"
    class Meta:
        ordering = ('small_name',)

#Вкус и вес
class Tastes(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    name = models.CharField(max_length=128)
    masses = models.CharField(max_length=64)
    
    class Meta:
        ordering = ('name',)
    def __str__(self):
        return f"{self.name} {self.masses}гр."

#Упаковки
class Packages(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    trade_marks = models.ForeignKey(TradeMarks,on_delete=models.CASCADE)
    tastes = models.ForeignKey(Tastes,on_delete=models.CASCADE)
    counts = models.IntegerField(default=24) #пачек в коробке
    packs = models.IntegerField(default=32) #коробок в паллете
    gtin_pack = models.CharField(max_length=254,null=True,blank=True)#gtin пачка
    gtin_small = models.CharField(max_length=254,null=True,blank=True)#gtin короб

    def __str__(self):
        return f"{self.trade_marks} - {self.tastes}"
    
    class Meta:
        ordering = ('trade_marks',)

# Клиенты - рабочие
class Customers(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    name = models.CharField(max_length=254)
    small_name = models.CharField(max_length=64,null=True)
    inn = models.CharField(max_length=12)
    profile_pic = models.FileField(null=True, default="no-photo.png",upload_to='customers-profiles/')
    address = models.TextField(default="",null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    trade_marks = models.ManyToManyField(TradeMarks,null=True)
    def __str__(self):
        return f"{self.small_name}"
    class Meta:
        ordering = ('small_name',)

#Заказы
class StatusOrders(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    name = models.CharField(max_length=64)
    
    def __str__(self):
        return self.name
    
class Orders(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    number_order = models.CharField(max_length=64)
    packages_order = models.JSONField(default={})
    date_create = models.DateField(default=date.today())
    date_in = models.DateField(default=date.today())
    date_out = models.DateField(default=date.today())
    date_update = models.DateField(default=date.today())
    customer = models.ForeignKey(Customers,on_delete=models.CASCADE,null=True,blank=True)
    choise_status = (("В работе","В работе"),("Произведён","Произведён"),("Промаркирован","Промаркирован"),("Отгружен","Отгружен"))
    status_order = models.ForeignKey(StatusOrders,on_delete=models.CASCADE,default=1)
    comments = models.TextField(default="",null=True,blank=True) 
    def __str__(self):
        return f"{self.customer} заказ № {self.number_order} от {self.date_in.strftime('%d.%m.%Y')}"
    class Meta:
        ordering = ('status_order', '-date_in',)

#Коды
class Codes(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    is_send = models.BooleanField(default=False)
    is_mark = models.BooleanField(default=False)
    is_read = models.BooleanField(default=False)
    code_big = models.CharField(default="",null=True,max_length=20,unique=True)
    code_small = models.JSONField(default={},null=True)
    packages_codes = models.FileField(null=True,blank=True,upload_to='codes/',max_length=254) #файл с кодами
    orders = models.ForeignKey(Orders,on_delete=models.CASCADE,null=True)
    packages = models.ForeignKey(Packages,on_delete=models.CASCADE)
    date_productions = models.DateField(default=date.today())
    date_add = models.DateField(default=date.today())
    date_send = models.DateField(blank=True,null=True)
    counts = models.IntegerField(null=True, default=0)
    user_update = models.ForeignKey(CustomUser,on_delete=models.CASCADE,blank=True,null=True)
    
    def __str__(self):
        return f"{self.packages.__str__()} от {self.date_productions.strftime('%d.%m.%Y')}"
    
    class Meta:
        ordering = ('-date_add','date_productions')
#Задание на отбор
class Tasks(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    codes_big = models.JSONField(default=[],null=True,blank=True)
    comments = models.TextField(default="",null=True,blank=True)
    is_send = models.BooleanField(default=False,null=True,blank=True)
    date_add = models.DateField(default=date.today(),null=True,blank=True)
    date_out = models.DateField(null=True,blank=True)

#План на день
class PlaneDay(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    date_plane = models.DateField(default=date.today())
    item = models.IntegerField(default=0,null=True)
    packages = models.ForeignKey(Packages,on_delete=models.CASCADE,null=True)
    counts_big = models.IntegerField(null=True, default=0)
    counts_small = models.CharField(null=True, default=0)
    counts_all = models.IntegerField(null=True, default=0)
    orders = models.ForeignKey(Orders,on_delete=models.CASCADE,null=True)
    is_over = models.BooleanField(default=False,null=True)
    counts_over_big = models.IntegerField(null=True, default=0)
    counts_over_small = models.CharField(null=True, default=0)
    counts_over_all = models.IntegerField(null=True, default=0)
    comments = models.TextField(default="",null=True,blank=True)
    date_productions = models.DateField(null=True)
    number_part = models.CharField(max_length=12,null=True) #номер партии
    line_choise = ((1,1),(2,2))
    number_line = models.IntegerField(default=1,choices=line_choise)
    def __str__(self):
        str_return = ""
        if self.packages:
            str_return += f"{self.packages.__str__()} "
        if self.counts_big:
            str_return += f"{self.counts_big}п. "
        if self.counts_small:
            str_return += f"{self.counts_small}кор. "
        if self.date_productions:
            str_return += f"от {self.date_productions.strftime('%d.%m.%Y')} "
        if not self.packages and not self.counts_big and not self.counts_small and not self.date_productions:
            str_return = f"{self.comments}"
        return str_return
    def save(self, *args, **kwargs):
        big = self.packages.packs
        small = self.packages.counts
        self.counts_all = self.counts_big*big + self.counts_small*small
        self.counts_over_all = self.counts_over_big*big + self.counts_over_small*small
        super().save()

#План производства
# class Planes(models.Model):
#     id = models.AutoField(primary_key=True)
#     objects = models.Manager()
#     date_plane = models.DateField(default=date.today())
#     params = models.JSONField(null=True)
#     key = models.UUIDField(null=True)
#     plane_day = models.ManyToManyField(PlaneDay, null=True)

class UserSKUD(models.Model):
    id = models.AutoField(primary_key=True)
    objects = models.Manager()
    params = models.JSONField(null=True, default={})


#EMAIL
class Domain(models.Model):
    name = models.CharField(max_length=255, unique=True)
    created = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name

class MailUser(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    domain = models.ForeignKey(Domain, on_delete=models.CASCADE)
    email = models.EmailField(unique=True)
    quota = models.IntegerField(default=1024)  # MB
    active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.email

class Alias(models.Model):
    source = models.EmailField()
    destination = models.EmailField()
    domain = models.ForeignKey(Domain, on_delete=models.CASCADE)
    active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.source} -> {self.destination}"


# # Админ
# class AdminHOD(models.Model):
#     id = models.AutoField(primary_key=True)
#     admin = models.OneToOneField(CustomUser, on_delete = models.CASCADE)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     objects = models.Manager()
# # Персонал - управление
# class Staffs(models.Model):
#     id = models.AutoField(primary_key=True)
#     admin = models.OneToOneField(CustomUser, on_delete = models.CASCADE)
#     gender = models.CharField(max_length=50,choices=gender_type,default="Муж.")
#     profile_pic = models.FileField(null=True, default="/media/no-photo.png")
#     address = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     delete_at = models.DateTimeField(null=True)
#     objects = models.Manager()
# # Сотрудники - рабочие
# class Students(models.Model):
#     id = models.AutoField(primary_key=True)
#     admin = models.OneToOneField(CustomUser, on_delete = models.CASCADE)
#     gender = models.CharField(max_length=50,choices=gender_type,default="Муж.")
#     profile_pic = models.FileField(null=True, default="/media/no-photo.png")
#     address = models.TextField(null=True)
#     #course_id = models.ForeignKey(Courses, on_delete=models.DO_NOTHING, default=1,null=True)
#     session_year_id = models.ForeignKey(SessionYearModel, on_delete=models.CASCADE,null=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     delete_at = models.DateTimeField(null=True)
#     objects = models.Manager()
# # Клиенты - рабочие
# class Customers(models.Model):
#     id = models.AutoField(primary_key=True)
#     admin = models.OneToOneField(CustomUser, on_delete = models.CASCADE)
#     inn = models.CharField(max_length=12)
#     profile_pic = models.FileField(null=True, default="/media/no-photo.png")
#     address = models.TextField(null=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#     delete_at = models.DateTimeField(null=True)
#     objects = models.Manager()


# class Attendance(models.Model):
#     # Subject Attendance
#     id = models.AutoField(primary_key=True)
#     subject_id = models.ForeignKey(Subjects, on_delete=models.DO_NOTHING)
#     attendance_date = models.DateField()
#     session_year_id = models.ForeignKey(SessionYearModel, on_delete=models.CASCADE)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     objects = models.Manager()


# class AttendanceReport(models.Model):
#     # Individual Student Attendance
#     id = models.AutoField(primary_key=True)
#     student_id = models.ForeignKey(Students, on_delete=models.DO_NOTHING)
#     attendance_id = models.ForeignKey(Attendance, on_delete=models.CASCADE)
#     status = models.BooleanField(default=False)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     objects = models.Manager()


# class LeaveReportStudent(models.Model):
#     id = models.AutoField(primary_key=True)
#     student_id = models.ForeignKey(Students, on_delete=models.CASCADE)
#     leave_date = models.CharField(max_length=255)
#     leave_message = models.TextField()
#     leave_status = models.IntegerField(default=0)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     objects = models.Manager()


# class LeaveReportStaff(models.Model):
#     id = models.AutoField(primary_key=True)
#     staff_id = models.ForeignKey(Staffs, on_delete=models.CASCADE)
#     leave_date = models.CharField(max_length=255)
#     leave_message = models.TextField()
#     leave_status = models.IntegerField(default=0)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     objects = models.Manager()


# class FeedBackStudent(models.Model):
#     id = models.AutoField(primary_key=True)
#     student_id = models.ForeignKey(Students, on_delete=models.CASCADE)
#     feedback = models.TextField()
#     feedback_reply = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     objects = models.Manager()


# class FeedBackStaffs(models.Model):
#     id = models.AutoField(primary_key=True)
#     staff_id = models.ForeignKey(Staffs, on_delete=models.CASCADE)
#     feedback = models.TextField()
#     feedback_reply = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     objects = models.Manager()



# class NotificationStudent(models.Model):
#     id = models.AutoField(primary_key=True)
#     student_id = models.ForeignKey(Students, on_delete=models.CASCADE)
#     message = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     objects = models.Manager()


# class NotificationStaffs(models.Model):
#     id = models.AutoField(primary_key=True)
#     stafff_id = models.ForeignKey(Staffs, on_delete=models.CASCADE)
#     message = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     objects = models.Manager()


# class StudentResult(models.Model):
#     id = models.AutoField(primary_key=True)
#     student_id = models.ForeignKey(Students, on_delete=models.CASCADE)
#     subject_id = models.ForeignKey(Subjects, on_delete=models.CASCADE)
#     subject_exam_marks = models.FloatField(default=0)
#     subject_assignment_marks = models.FloatField(default=0)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     objects = models.Manager()


#Creating Django Signals

# It's like trigger in database. It will run only when Data is Added in CustomUser model

# @receiver(post_save, sender=CustomUser)
# # Now Creating a Function which will automatically insert data in HOD, Staff or Student
# def create_user_profile(sender, instance, created, **kwargs):
#     # if Created is true (Means Data Inserted)
#     if created:
#         # Check the user_type and insert the data in respective tables
#         if instance.user_type == 1:
#             AdminHOD.objects.create(admin=instance)
#         if instance.user_type == 2:
#             Staffs.objects.create(admin=instance, course_id=JobTittle.objects.get(id=2), address="", profile_pic="/media/no-photo.png", gender="Муж.")
#         if instance.user_type == 3:
#             Students.objects.create(admin=instance, course_id=JobTittle.objects.get(id=2), address="", profile_pic="/media/no-photo.png", gender="Муж.")
#         if instance.user_type == 4:
#             Customers.objects.create(admin=instance, address="", profile_pic="/media/no-photo.png")
    

# @receiver(post_save, sender=CustomUser)
# def save_user_profile(sender, instance, **kwargs):
#     if instance.user_type == 1:
#         instance.adminhod.save()
#     if instance.user_type == 2:
#         instance.staffs.save()
#     if instance.user_type == 3:
#         instance.students.save()
    

@receiver(pre_save, sender=PermisionUser)
def permision_user_created(sender, instance, **kwargs):
    if not instance.key:
        tr_name = translit(instance.name,"ru",reversed=True)
        instance.key = tr_name.lower().replace('\'','').replace(' ','_').replace('\"','')

@receiver(pre_save, sender=RolesUser)
def roles_user_created(sender, instance, **kwargs):
    if not instance.key:
        tr_name = translit(instance.name,"ru",reversed=True)
        instance.key = tr_name.lower().replace('\'','').replace(' ','_').replace('\"','')

# @receiver(pre_save, sender=Planes)
# def planes_created(sender, instance, **kwargs):
#     if not instance.key:
#         instance.key = uuid.uuid4()