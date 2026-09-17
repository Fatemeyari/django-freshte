from django.shortcuts import render

from django.views.generic import TemplateView


class ListFormView(TemplateView):
    template_name = 'forms/forms.html'