import flask
 
app = flask.Flask(__name__)
 
 
@app.route("/")
def home():
    return flask.render_template("activity.html")
 
 
@app.route("/track", methods=["POST"])
def track_water():
    # Handling form data with request
    name = flask.request.form["name"]
    goal = int(flask.request.form["goal"])
    glasses = int(flask.request.form["glasses"])
 
    remaining = goal - glasses
 
    if glasses >= goal:
        message = "Great job! You reached your water intake goal today."
        status = "Goal completed"
        remaining = 0
    else:
        message = "Keep going! You still need to drink more water."
        status = "Goal not completed"
 
    # Passing data to the HTML template using Jinja2
    return flask.render_template(
        "activity.html",
        name=name,
        goal=goal,
        glasses=glasses,
        remaining=remaining,
        message=message,
        status=status
    )
 
 
if __name__ == "__main__":
    app.run(debug=True)
