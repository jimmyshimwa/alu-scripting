#!/usr/bin/python3
"""Module that queries the Reddit API for the subscribers of a subreddit."""
import requests

HEADERS = {"User-Agent": "linux:alu-scripting:v1.0 (by /u/alu_student)"}


def number_of_subscribers(subreddit):
    """Return the number of subscribers of a subreddit.

    Return 0 if the subreddit is not valid.
    """
    url = "https://www.reddit.com/r/{}/about.json".format(subreddit)
    response = requests.get(url, headers=HEADERS, allow_redirects=False)
    if response.status_code != 200:
        return 0
    return response.json().get("data", {}).get("subscribers", 0)
