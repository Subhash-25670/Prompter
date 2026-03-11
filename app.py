from flask import Flask, request, render_template_string
from main import optimize_prompt

app = Flask(__name__)

HTML = """
<h2>AI Prompt Optimizer</h2>

<form method="post">
<textarea name="prompt" rows="5" cols="60" placeholder="Enter your prompt"></textarea><br><br>
<button type="submit">Optimize Prompt</button>
</form>

{% if result %}
<h3>Structured Prompt:</h3>
<pre>{{result}}</pre>
{% endif %}
"""


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        user_prompt = request.form["prompt"]

        result = optimize_prompt(user_prompt)

    return render_template_string(HTML, result=result)


if __name__ == "__main__":
    app.run(debug=True)