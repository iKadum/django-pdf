from django.shortcuts import render
from .functions import *

TEMPLATE_PATH = "PDF_app/html_template.html"


def home(request):
    context = {}
    return render(request, "PDF_app/main.html", context)


# pdf page from html template generated with xhtml2pdf
def pdf_from_template(request):
    html = render_html_from_template(TEMPLATE_PATH)
    buffer = pdf_from_html(html)
    response = HttpResponse(buffer.getbuffer(), content_type="application/pdf")
    # response["Content-Disposition"] = 'attachment; filename="testfile.pdf"'  # download a new pdf file
    return response


# html page from html template
def html_from_template(request):
    html = render_html_from_template(TEMPLATE_PATH)
    response = HttpResponse(html)
    return response
