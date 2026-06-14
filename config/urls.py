from django.contrib import admin
from django.urls import path
from words.views import words,faq,gallery,pricing,features

urlpatterns = [
    path('word/', words),
    path('faq/', faq),
    path('gallery/', gallery),
    path('pricing/', pricing),
    path('features/', features),
    path('admin/', admin.site.urls),
]
