from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.shortcuts import render
from .models import Quote


def quote_of_the_day(request):
    # This view can be used to display a quote of the day
    # For now, we will just return a placeholder message
    quote=Quote()
    random_quote= quote.select_random_quote().to_dict() if quote.select_random_quote()!=None else {'text': 'No quotes available', 'author': 'N/A'}
    return render(request, 'quotes/quote_of_the_day.html', random_quote)