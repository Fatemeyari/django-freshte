from django.shortcuts import render
from django.views.generic import TemplateView


class HomeView(TemplateView):
    template_name = 'website/home.html'

class ContactUsView(TemplateView):
    template_name = 'website/contact-us.html'

class AboutUsView(TemplateView):
    template_name = 'website/about-us.html'
