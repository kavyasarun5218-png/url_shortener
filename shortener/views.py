from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import URL
from django.urls import reverse

def home(request):
    """Home page with URL shortening form"""
    return render(request, 'shortener/home.html')

@require_http_methods(["POST"])
def shorten_url(request):
    """Create a shortened URL"""
    original_url = request.POST.get('url')
    
    if not original_url:
        return JsonResponse({'error': 'URL is required'}, status=400)
    
    # Add https:// if not present
    if not original_url.startswith(('http://', 'https://')):
        original_url = 'https://' + original_url
    
    # Check if URL already exists
    existing_url = URL.objects.filter(original_url=original_url).first()
    if existing_url:
        url_obj = existing_url
    else:
        url_obj = URL.objects.create(original_url=original_url)
    
    short_url = request.build_absolute_uri(reverse('redirect_url', args=[url_obj.short_code]))
    
    return JsonResponse({
        'success': True,
        'short_url': short_url,
        'short_code': url_obj.short_code,
        'original_url': url_obj.original_url
    })

def redirect_url(request, short_code):
    """Redirect to original URL and increment click count"""
    url_obj = get_object_or_404(URL, short_code=short_code)
    url_obj.increment_clicks()
    return redirect(url_obj.original_url)

def stats(request, short_code):
    """Display statistics for a shortened URL"""
    url_obj = get_object_or_404(URL, short_code=short_code)
    short_url = request.build_absolute_uri(reverse('redirect_url', args=[url_obj.short_code]))
    
    context = {
        'url': url_obj,
        'short_url': short_url
    }
    return render(request, 'shortener/stats.html', context)

def all_urls(request):
    """Display all shortened URLs"""
    urls = URL.objects.all()[:50]  # Limit to 50 most recent
    return render(request, 'shortener/all_urls.html', {'urls': urls})