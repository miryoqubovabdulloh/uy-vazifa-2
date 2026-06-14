from django.shortcuts import render

# Create your views here.
def words(request):
    return render(request, 'index.html')

def gallery(request):
    return render(request, 'index.html')

def features(request):
    return render(request, 'index.html')

def pricing(request):
    return render(request, 'index.html')

def faq(request):
    return render(request, 'index.html')