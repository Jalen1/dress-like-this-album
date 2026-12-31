from django.http import JsonResponse

def search_albums(request):
    query = request.GET.get("q", "")
    return JsonResponse({"query" : query, "results": []})
