# geeks/views.py
from django.http import HttpResponse
import datetime
from django.shortcuts import render
from student.models import Student

def current_datetime(request):
    # now = datetime.datetime.now()
    # return HttpResponse(f"<h1>It is now {now}</h1>")
    if (request.method=="POST"):
        name=request.POST.get("name")
        email=request.POST.get("email")
        password=request.POST.get("password")
        masked_password = "*" * len(password)


        return HttpResponse(f"newpage name = {name} \nemail={email}\n password={masked_password}")

    return render(request,"student.html")


def dbWork(request):
    # obj=Student.objects.create(name="shyam",age=50,address="htd")
    # s=Student.objects.all()
    s=Student.objects.get(id=6)
    s.name="shyameeeeee"
    s.save()
    return HttpResponse("done")