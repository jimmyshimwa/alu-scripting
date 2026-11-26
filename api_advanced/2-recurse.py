#!/usr/bin/python3
"""Module that recursively collects the titles of all hot posts."""
import requests

HEADERS = {"User-Agent": "linux:alu-scripting:v1.0 (by /u/alu_student)"}


def recurse(subreddit, hot_list=[], after=None):
    """Return a list of the titles of all hot posts of a subreddit.

    Return None if the subreddit is not valid.
    """
    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    params = {"limit": 100}
    if after:
        params["after"] = after
    response = requests.get(url, headers=HEADERS, params=params,
                            allow_redirects=False)
    if response.status_code != 200:
        return hot_list if hot_list else None
    data = response.json().get("data", {})
    titles = [child.get("data", {}).get("title")
              for child in data.get("children", [])]
    hot_list = hot_list + titles
    after = data.get("after")
    if after is None:
        return hot_list
    return recurse(subreddit, hot_list, after)
