#!/usr/bin/env python3
"""Clips et VOD Twitch d'Anyme023 (sans clé API). Usage : twitch_anyme.py [clips LAST_DAY|LAST_WEEK|LAST_MONTH] | [vods N]"""
import json, sys, urllib.request
def gql(q):
    r = urllib.request.Request("https://gql.twitch.tv/gql", json.dumps({"query": q}).encode(), {"Client-Id": "kimne78kx3ncx6brgo4mv6wki5h1ko"})
    return json.load(urllib.request.urlopen(r, timeout=30))
mode = sys.argv[1] if len(sys.argv) > 1 else "clips"
if mode == "vods":
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    d = gql('query{user(login:"anyme023"){videos(first:%d,type:ARCHIVE){edges{node{id title lengthSeconds createdAt viewCount}}}}}' % n)
    for e in d["data"]["user"]["videos"]["edges"]:
        v = e["node"]; print(f'{v["createdAt"][:10]} | {v["lengthSeconds"]/3600:.1f} h | {v["viewCount"]:>8} | {v["id"]} | {v["title"]}')
else:
    period = sys.argv[2] if len(sys.argv) > 2 else "LAST_WEEK"
    d = gql('query{user(login:"anyme023"){clips(first:50,criteria:{period:%s,sort:VIEWS_DESC}){edges{node{slug title viewCount durationSeconds createdAt videoOffsetSeconds video{id}}}}}}' % period)
    for e in d["data"]["user"]["clips"]["edges"]:
        c = e["node"]; print(f'{c["viewCount"]:>7} | {c["durationSeconds"]:>3.0f}s | {c["createdAt"][:10]} | {c["slug"]} | {(c["video"] or {}).get("id")}@{c["videoOffsetSeconds"]} | {c["title"]}')
