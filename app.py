from flask import Flask, render_template, request, redirect, url_for
from fetch_data import fetch_user_profile
from analyze_data import analyze_profile_data
import io
import base64
from matplotlib.figure import Figure
from visualize import plot_problem_distribution

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        username = request.form.get("username")
        try:
            raw_data = fetch_user_profile(username)
            profile = analyze_profile_data(raw_data)

            # Create pie chart as an image in memory
            fig = Figure()
            ax = fig.subplots()
            labels = ['Easy', 'Medium', 'Hard']
            counts = [profile['Easy'], profile['Medium'], profile['Hard']]
            ax.pie(counts, labels=labels, autopct='%1.1f%%', startangle=140)
            ax.axis('equal')
            ax.set_title(f"Problem Distribution for {profile['Username']}")

            buf = io.BytesIO()
            fig.savefig(buf, format="png")
            buf.seek(0)
            image_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')
            buf.close()

            return render_template("index.html", profile=profile, chart=image_base64)

        except Exception as e:
            error = str(e)
            return render_template("index.html", error=error)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
