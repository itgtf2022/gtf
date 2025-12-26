from django.shortcuts import render
# from django_project.settings import STATIC_ROOT
# Create your views here.

def index(request):
	# print(STATIC_ROOT)
	return render(request, 'home/index_home.html',{})