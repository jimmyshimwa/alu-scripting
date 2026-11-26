#!/usr/bin/python3
"""Module that recursively counts keywords in the hot post titles."""
import requests

HEADERS = {"User-Agent": "linux:alu-scripting:v1.0 (by /u/alu_student)"}


def count_words(subreddit, word_list, after=None, counts=None):
    """Print a sorted count of the given keywords found in hot post titles.

    Print nothing if the subreddit is not valid or nothing matches.
    """
    words = [word.lower() for word in word_list]
    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    params = {"limit": 100}
    if after:
        params["after"] = after
    response = requests.get(url, headers=HEADERS, params=params,
                            allow_redirects=False)
    if response.status_code != 200:
        return
    if counts is None:
        counts = {}
    data = response.json().get("data", {})
    for child in data.get("children", []):
        title = child.get("data", {}).get("title") or ""
        for token in title.lower().split():
            if token in words:
                counts[token] = counts.get(token, 0) + 1
    after = data.get("after")
    if after is not None:
        return count_words(subreddit, word_list, after, counts)
    results = {}
    for word in set(words):
        total = counts.get(word, 0) * words.count(word)
        if total > 0:
            results[word] = total
    for word, total in sorted(results.items(),
                              key=lambda item: (-item[1], item[0])):
        print("{}: {}".format(word, total))
