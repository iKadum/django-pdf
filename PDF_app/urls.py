from django.urls import path
from .views import *

urlpatterns = [
    path("", home, name="home"),
    path("html-template/", html_from_template, name="html_template"),
    path("pdf-template/", pdf_from_template, name="pdf_template"),
]
