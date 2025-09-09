from django.views.generic.base import TemplateView
from .utils import get_projects
from .forms import ContactForm
from django.http import HttpResponseNotAllowed, JsonResponse

class HomeTemplateView(TemplateView):
    template_name = "pages/index.html"

    def render_to_response(self, context, **kwargs):
        response = super(HomeTemplateView, self).render_to_response(context, **kwargs)
        return response
    
    def get_context_data(self, **kwargs):
        context = super(HomeTemplateView, self).get_context_data(**kwargs)
        return context

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            return JsonResponse({"message":"success"})
        else:
            return JsonResponse({"error":"error in form data"})    
    else:
        return HttpResponseNotAllowed(['POST'])
