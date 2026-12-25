"""Revana helper: upload refs on Kie's free host, quote, run, poll, download. Key is proxy-injected."""
import json, subprocess, sys, time, urllib.request
def sh(*a): return subprocess.run(a, capture_output=True, text=True).stdout
def upload(path):
    o = sh("curl","-sS","-X","POST","https://kieai.redpandaai.co/api/file-stream-upload","-F",f"file=@{path}","-F","uploadPath=revana-test")
    return json.loads(o)["data"]["downloadUrl"]
def api(method, path, body=None):
    cmd = ["curl","-sS","--compressed","-X",method,"https://api.revana.si"+path,"-H","Content-Type: application/json"]
    if body is not None: cmd += ["-d", json.dumps(body)]
    return json.loads(sh(*cmd))
def run(body, out):
    q = api("POST","/v1/generations/quote",body); print("quote", json.dumps(q)[:300])
    return q
