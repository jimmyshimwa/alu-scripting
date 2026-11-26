#!/usr/bin/python3
"""Module that prints the titles of the first 10 hot posts of a subreddit."""
import requests

HEADERS = {"User-Agent": "linux:alu-scripting:v1.0 (by /u/alu_student)"}


def top_ten(subreddit):
    """Debug version: print what the response looks like."""
    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    try:
        response = requests.get(url, headers=HEADERS, params={"limit": 10},
                                allow_redirects=False)
    except Exception as err:
        print("REQUEST ERROR", repr(err))
        return
    print("TYPE", type(response))
    print("STATUS", getattr(response, "status_code", "missing"))
    print("TEXT", str(getattr(response, "text", "missing"))[:200])
