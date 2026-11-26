#!/usr/bin/python3
"""Module that prints the titles of the first 10 hot posts of a subreddit."""
import requests

HEADERS = {"User-Agent": "linux:alu-scripting:v1.0 (by /u/alu_student)"}


def top_ten(subreddit):
    """Print the titles of the first 10 hot posts of a subreddit.

    Print None if the subreddit is not valid.
    """
    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    try:
        response = requests.get(url, headers=HEADERS, params={"limit": 10},
                                allow_redirects=False)
        children = response.json()["data"]["children"]
    except Exception:
        print(None)
        return
    for child in children[:10]:
        print(child.get("data", {}).get("title"))
