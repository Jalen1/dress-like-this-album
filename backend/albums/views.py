import requests
from django.http import JsonResponse
from albums.services import find_albums

def search_albums(request):
    query = request.GET.get("q", "").strip()
    if not query:
        return JsonResponse({"query": query, "results": []})
    
    try:
        results = find_albums(query)
    except requests.RequestException:
        return JsonResponse({"error": "Album search is busy. Try again."}, status=503)
    
    return JsonResponse({"query":query, "results":results})

