from django import forms 
from django.forms import Form
from dashboard.models import JobTittle, Domain, MailUser, Alias
# , SessionYearModel


class DateInput(forms.DateInput):
    input_type = "date"


class AddStudentForm(forms.Form):
    email = forms.EmailField(label="Email адрес", max_length=50, widget=forms.EmailInput(attrs={"class":"form-control"}))
    phone = forms.CharField(label="Телефон",max_length=18, widget=forms.TextInput(attrs={"class":"form-control","id":"id_phone"}))
    first_name = forms.CharField(label="Имя", max_length=50, widget=forms.TextInput(attrs={"class":"form-control"}))
    last_name = forms.CharField(label="Фамилия", max_length=50, widget=forms.TextInput(attrs={"class":"form-control"}))
    username = forms.CharField(label="Логин", max_length=50, widget=forms.TextInput(attrs={"class":"form-control"}))
    address = forms.CharField(label="Адрес", max_length=50, widget=forms.TextInput(attrs={"class":"form-control"}))
    password = forms.CharField(label="Пароль", max_length=50, widget=forms.PasswordInput(attrs={"class":"form-control"}))
    user_permision =forms.SelectMultiple(attrs={"class":"form-control","multiple":"true"})
    #For Displaying Courses
    try:
        courses = JobTittle.objects.all()
        course_list = []
        for course in courses:
            single_course = (course.id, course.course_name)
            course_list.append(single_course)
    except:
        course_list = []
    
    #For Displaying Session Years
    # try:
    #     session_years = SessionYearModel.objects.all()
    #     session_year_list = []
    #     for session_year in session_years:
    #         single_session_year = (session_year.id, str(session_year.session_start_year)+" to "+str(session_year.session_end_year))
    #         session_year_list.append(single_session_year)
            
    # except:
    #     session_year_list = []
    
    gender_list = (
        ('Male','Мужской'),
        ('Female','Женский')
    )
    
    course_id = forms.ChoiceField(label="Подразделение", choices=course_list, widget=forms.Select(attrs={"class":"form-control"}))
    gender = forms.ChoiceField(label="Пол", choices=gender_list, widget=forms.Select(attrs={"class":"form-control"}))
    # session_year_id = forms.ChoiceField(label="Session Year", choices=session_year_list, widget=forms.Select(attrs={"class":"form-control"}))
    # session_start_year = forms.DateField(label="Session Start", widget=DateInput(attrs={"class":"form-control"}))
    # session_end_year = forms.DateField(label="Session End", widget=DateInput(attrs={"class":"form-control"}))
    profile_pic = forms.FileField(label="Фото", required=False, widget=forms.FileInput(attrs={"class":"form-control"}))



class EditStudentForm(forms.Form):
    email = forms.EmailField(label="Email", max_length=50, widget=forms.EmailInput(attrs={"class":"form-control"}))
    phone = forms.CharField(label="Телефон",max_length=18, widget=forms.TextInput(attrs={"class":"form-control","id":"id_phone"}))
    first_name = forms.CharField(label="First Name", max_length=50, widget=forms.TextInput(attrs={"class":"form-control"}))
    last_name = forms.CharField(label="Last Name", max_length=50, widget=forms.TextInput(attrs={"class":"form-control"}))
    username = forms.CharField(label="Username", max_length=50, widget=forms.TextInput(attrs={"class":"form-control"}))
    address = forms.CharField(label="Address", max_length=50, widget=forms.TextInput(attrs={"class":"form-control"}))
    user_permision =forms.SelectMultiple(attrs={"class":"form-control","multiple":"true"})
    #For Displaying Courses
    try:
        jobtitles = JobTittle.objects.all()
        jobtitle_list = []
        for jobtitle in jobtitles:
            single_jobtitle = (jobtitle.id, jobtitle.jobtitle_name)
            jobtitle_list.append(single_jobtitle)
    except:
        jobtitle_list = []

    # #For Displaying Session Years
    # try:
    #     session_years = SessionYearModel.objects.all()
    #     session_year_list = []
    #     for session_year in session_years:
    #         single_session_year = (session_year.id, str(session_year.session_start_year)+" to "+str(session_year.session_end_year))
    #         session_year_list.append(single_session_year)
            
    # except:
    session_year_list = []

    
    gender_list = (
        ('Male','Мужской'),
        ('Female','Женский')
    )
    
    course_id = forms.ChoiceField(label="Course", choices=jobtitle_list, widget=forms.Select(attrs={"class":"form-control"}))
    gender = forms.ChoiceField(label="Gender", choices=gender_list, widget=forms.Select(attrs={"class":"form-control"}))
    session_year_id = forms.ChoiceField(label="Session Year", choices=session_year_list, widget=forms.Select(attrs={"class":"form-control"}))
    # session_start_year = forms.DateField(label="Session Start", widget=DateInput(attrs={"class":"form-control"}))
    # session_end_year = forms.DateField(label="Session End", widget=DateInput(attrs={"class":"form-control"}))
    profile_pic = forms.FileField(label="Profile Pic", required=False, widget=forms.FileInput(attrs={"class":"form-control"}))
	
#Email
class DomainForm(forms.ModelForm):
    class Meta:
        model = Domain
        fields = ['name', 'active']

class MailUserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model = MailUser
        fields = ['email', 'domain', 'quota', 'active']

class AliasForm(forms.ModelForm):
    class Meta:
        model = Alias
        fields = ['source', 'destination', 'domain', 'active']