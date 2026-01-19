from flask import Flask, render_template, request, jsonify
from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.ucs import ucs
from algorithms.astar import astar

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/solve", methods=["POST"])
def solve():
    data = request.json
    maze = data["maze"] 
    start = data["start"]
    goal = data["goal"]
    algo = data.get("algorithm", "BFS")

    rows = len(maze)
    cols = len(maze[0])

    if algo == "DFS":
        visited, path = dfs(maze, start, goal, rows, cols)
    elif algo == "UCS":
        visited, path = ucs(maze, start, goal, rows, cols)
    elif algo == "A*":
        visited, path = astar(maze, start, goal, rows, cols)
    else:
        visited, path = bfs(maze, start, goal, rows, cols)

    return jsonify({"visited": visited, "path": path})

if __name__ == "__main__":
    app.run(debug=True)
