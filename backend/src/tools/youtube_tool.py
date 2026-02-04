import os
import requests


def get_youtube_videos(subject: str, concept: str):
    """
    Get YouTube video recommendations for a concept
    Uses YouTube Data API if available, otherwise returns curated suggestions
    """

    youtube_api_key = os.getenv("YOUTUBE_API_KEY", "")

    if youtube_api_key:
        try:
            return fetch_youtube_videos_api(subject, concept, youtube_api_key)
        except Exception as e:
            print(f"YouTube API error: {e}")

    # Fallback to curated video suggestions
    return get_curated_videos(subject, concept)


def fetch_youtube_videos_api(subject: str, concept: str, api_key: str):
    """
    Fetch videos using YouTube Data API
    """
    search_query = f"{subject} {concept} tutorial"
    url = "https://www.googleapis.com/youtube/v3/search"

    params = {
        "part": "snippet",
        "q": search_query,
        "type": "video",
        "maxResults": 3,
        "key": api_key,
        "order": "relevance",
        "videoDuration": "medium",
    }

    response = requests.get(url, params=params)
    data = response.json()

    videos = []
    if "items" in data:
        for item in data["items"]:
            video_id = item["id"]["videoId"]
            videos.append({
                "title": item["snippet"]["title"],
                "url": f"https://www.youtube.com/watch?v={video_id}",
                "thumbnail": item["snippet"]["thumbnails"]["medium"]["url"],
                "channel": item["snippet"]["channelTitle"],
                "description": item["snippet"]["description"][:150] + "..."
            })

    return videos


def get_curated_videos(subject: str, concept: str):
    """
    Return curated YouTube video suggestions based on concept
    """

    video_database = {
        "OOPS": {
            "Inheritance": [
                {
                    "title": "Object Oriented Programming - Inheritance Explained",
                    "url": "https://www.youtube.com/results?search_query=OOP+inheritance+tutorial",
                    "channel": "Search results for: OOP Inheritance",
                    "description": "Comprehensive tutorial on inheritance in OOP with examples"
                },
                {
                    "title": "Java Inheritance Tutorial - Full Course",
                    "url": "https://www.youtube.com/results?search_query=java+inheritance+complete+tutorial",
                    "channel": "Search results for: Java Inheritance",
                    "description": "Complete guide to understanding inheritance with practical examples"
                },
                {
                    "title": "Types of Inheritance in OOP",
                    "url": "https://www.youtube.com/results?search_query=types+of+inheritance+programming",
                    "channel": "Search results for: Inheritance Types",
                    "description": "Learn about single, multiple, multilevel, and hierarchical inheritance"
                }
            ]
        },
        "OS": {
            "Deadlocks": [
                {
                    "title": "Deadlock in Operating System Explained",
                    "url": "https://www.youtube.com/results?search_query=deadlock+operating+system+tutorial",
                    "channel": "Search results for: OS Deadlocks",
                    "description": "Complete explanation of deadlock conditions and prevention methods"
                },
                {
                    "title": "Coffman Conditions for Deadlock",
                    "url": "https://www.youtube.com/results?search_query=coffman+conditions+deadlock",
                    "channel": "Search results for: Coffman Conditions",
                    "description": "Understanding the four necessary conditions for deadlock"
                }
            ]
        },
        "DBMS": {
            "Normalization": [
                {
                    "title": "Database Normalization Explained - All Normal Forms",
                    "url": "https://www.youtube.com/results?search_query=database+normalization+tutorial",
                    "channel": "Search results for: DB Normalization",
                    "description": "Complete guide to 1NF, 2NF, 3NF, and BCNF with examples"
                },
                {
                    "title": "How to Normalize a Database",
                    "url": "https://www.youtube.com/results?search_query=how+to+normalize+database",
                    "channel": "Search results for: Database Design",
                    "description": "Step-by-step process of normalizing database tables"
                }
            ]
        },
        "CN": {
            "TCP/IP Model": [
                {
                    "title": "TCP/IP Model Explained - All 4 Layers",
                    "url": "https://www.youtube.com/results?search_query=TCP+IP+model+tutorial",
                    "channel": "Search results for: TCP/IP",
                    "description": "Complete explanation of the TCP/IP model and how it works"
                },
                {
                    "title": "Difference Between TCP and UDP",
                    "url": "https://www.youtube.com/results?search_query=TCP+vs+UDP",
                    "channel": "Search results for: TCP vs UDP",
                    "description": "Understanding when to use TCP and when to use UDP"
                }
            ]
        }
    }

    # Try to get specific videos
    if subject in video_database and concept in video_database[subject]:
        return video_database[subject][concept]

    # Try partial matching
    if subject in video_database:
        for stored_concept, videos in video_database[subject].items():
            if stored_concept.lower() in concept.lower() or concept.lower() in stored_concept.lower():
                return videos

    # Generic suggestion
    return [{
        "title": f"{concept} in {subject} - Video Search",
        "url": f"https://www.youtube.com/results?search_query={subject}+{concept}+tutorial",
        "channel": f"Search results for: {subject} {concept}",
        "description": f"Find tutorials about {concept} in {subject}"
    }]
