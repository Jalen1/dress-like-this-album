import time 

import requests
import os

SEARCH_URL = "https://musicbrainz.org/ws/2/release-group/"
HEADERS = {"User-Agent": f"DressLikeThisAlbum/0.1 ({os.environ['CONTACT_EMAIL']})"}

def fetch_release_groups(query):
    text = query.replace("\\", " ").replace('"', " ").strip()
    
    params = {
        "query": f'(releasegroup:"{text}" OR artist:"{text}") AND primarytype:album',
        "fmt": "json",
        "limit": 100
    }
    
    for attempt in range(4):
        response = requests.get(SEARCH_URL, params=params, headers=HEADERS, timeout=10)
        if response.status_code != 503:
            break
        
        time.sleep(2)
        
    response.raise_for_status()
    return response.json()["release-groups"]


def to_album(group):
    return {
        "id" : group["id"],
        "title" : group["title"],
        "artist" : group["artist-credit"][0]["name"],
        "year" : group.get("first-release-date", "")[:4],
        "cover" : f"https://coverartarchive.org/release-group/{group['id']}/front-250",
    }
    
    
def find_albums(query):
    groups = fetch_release_groups(query)
    studio = [g for g in groups if not g.get("secondary-types")]
    studio.sort(key=lambda g : g["count"], reverse=True)
    return [to_album(g) for g in studio[:10]]
    