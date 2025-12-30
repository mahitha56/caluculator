from flask import Flask, render_template, request

app = Flask(__name__)

def love_calculator(name1, name2):
    combined = (name1 + name2).lower()
    true_count = sum(combined.count(c) for c in "true")
    love_count = sum(combined.count(c) for c in "love")
    return int(str(true_count) + str(love_count))

@app.route("/", methods=["GET", "POST"])
def index():
    score = None
    message = ""

    if request.method == "POST":
        name1 = request.form["name1"]
        name2 = request.form["name2"]
        score = love_calculator(name1, name2)

        if score >= 90:
            message = "💘 Soulmates"
        elif score >= 60:
            message = "❤️ Strong Compatibility"
        elif score >= 40:
            message = "😊 Can work with effort"
        else:
            message = "🙂 Better as friends"

    return render_template("index.html", score=score, message=message)

if __name__ == "__main__":
    app.run(debug=True)
