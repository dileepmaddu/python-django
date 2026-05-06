from django.shortcuts import render


# Create your views here.
def homepage(request):
    return render(request,'home.html')
def loginpage(request):
    return render(request,'login.html')
def registerpage(request):
    return render(request,'register.html')
def dashboardpage(request):
    return render(request,'dashboard.html')
def updatepage(request):
    return render(request,'update.html')
def deletepage(request):
    return render(request,'delete.html')


