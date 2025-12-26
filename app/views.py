from django.shortcuts import render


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
