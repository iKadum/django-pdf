from io import BytesIO
import datetime
import os
import random

from django.http import HttpResponse
from django.template.loader import get_template
from django.conf import settings

from xhtml2pdf import pisa
from xhtml2pdf.files import pisaFileObject

from .data import *


# get the current date
def get_date():
    now = datetime.datetime.now()
    date = now.strftime("%d.%m.%Y.")
    return date


# render html from dynamic template
def render_html_from_template(template_path):
    date = get_date()
    number = random.randint(100, 1000)  # document no.
    price1 = random.randint(1, 100000)  # price in cents
    price2 = random.randint(1, 100000)
    price3 = random.randint(1, 100000)
    total = price1 + price2 + price3

    # # get absolute path to the font folder (xhtml2pdf can not find django static folder)
    # font_path = os.path.join(settings.STATIC_ROOT, "fonts")
    # font_path = font_path.replace("\\", "/")  # for windows compatibility (your pc)

    # get absolute path to the static folder (xhtml2pdf can not find django static folder)
    static_path = os.path.abspath(settings.STATIC_ROOT)
    static_path = static_path.replace("\\", "/")  # for windows compatibility (your pc)

    # data imported from data.py
    context = {
        "number": number,
        # "font_path": font_path,
        "static_path": static_path,
        "date": date,
        "name": name,
        "title": title,
        "city": city,
        "header": header,
        "text1": text1,
        "text2": text2,
        "text3": text3,
        "text4": text4,
        "text5": text5,
        "text6": text6,
        "text7": text7,
        "text8": text8,
        "text9": text9,
        "text10": text10,
        "text11": text11,
        "text12": text12,
        "text13": text13,
        "text14": text14,
        "item1": item1,
        "item2": item2,
        "item3": item3,
        "price1": str(price1 / 100),  # convert cents to euros
        "price2": str(price2 / 100),
        "price3": str(price3 / 100),
        "total": str(total / 100),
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
