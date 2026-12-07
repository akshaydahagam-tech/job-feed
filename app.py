"""GET /jobs?city=Pune&q=analyst[&fresher_only=false]  ->  JSON, newest first."""
from flask import Flask, jsonify, redirect, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()

@app.get("/")
def index():
    return redirect("/jobs")

@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
    res = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"), fresher_only=fresher_only)
    resp = jsonify(res)
    resp.headers["Access-Control-Allow-Origin"] = "*"
    return resp

if __name__ == "__main__":
    app.run(port=8000)
