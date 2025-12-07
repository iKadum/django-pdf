from io import BytesIO
import datetime
import os
import random

from django.http import HttpResponse
from django.template.loader import get_template
from django.conf import settings

from xhtml2pdf import pisa
from xhtml2pdf.files import pisaFileObject


# get the current date
def get_date():
    now = datetime.datetime.now()
    date = now.strftime("%d.%m.%Y.")
    return date


# render html from dynamic template
def get_html_from_template(template_path):
    # get some data for testing
    number = random.randint(100, 1000)  # document no.
    price1 = random.randint(1, 100000)  # price in cents
    price2 = random.randint(1, 100000)
    price3 = random.randint(1, 100000)
    total = price1 + price2 + price3
    title = "PDF Document"
    name = "Igor Kadum"
    city = "München"  # testing german letters
    date = get_date()

    # get absolute path to the font folder (xhtml2pdf can not find django static folder)
    font_path = os.path.join(settings.STATIC_ROOT, "fonts")
    font_path = font_path.replace("\\", "/")  # for windows compatibility (your pc)

    img_path = os.path.join(settings.STATIC_ROOT, "img")

    context = {
        "number": number,
        "font_path": font_path,
        "img_path": img_path,
        "date": date,
        "name": name,
        "title": title,
        "city": city,
        "price1": str(price1/100),  # convert cents to euros
        "price2": str(price2/100),
        "price3": str(price3/100),
        "total": str(total/100),
    }

    template = get_template(template_path)
    html = template.render(context)
    return html


# generate html page from html with xhtml2pdf
def pdf_from_html(html):
    buffer = BytesIO()

    # patch temporary file resolution when loading fonts
    pisaFileObject.getNamedFile = lambda self: self.uri

    pisa_status = pisa.CreatePDF(html.encode('utf-8'), dest=buffer, encoding='UTF-8')

    if pisa_status.err:
        return HttpResponse("Error generating PDF", status=400)

    return buffer
