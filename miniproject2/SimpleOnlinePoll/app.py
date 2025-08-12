from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Store votes as a list of dicts: {"name": str, "option": str}
votes = []

# Poll form HTML template
poll_form_html = """
<!DOCTYPE html>
<html>
<head><title>Simple Poll</title></head>
<body>
  <h2>Vote for your favorite option</h2>
  <form action="{{ url_for('vote') }}" method="POST">
    <label>Name: <input type="text" name="name" required></label><br><br>
    <label>
      <input type="radio" name="option" value="A" required> Option A
    </label><br>
    <label>
      <input type="radio" name="option" value="B"> Option B
    </label><br>
    <label>
      <input type="radio" name="option" value="C"> Option C
    </label><br><br>
    <input type="submit" value="Submit Vote">
  </form>
</body>
</html>
"""

@app.route('/poll')
def poll():
    return render_template_string(poll_form_html)

@app.route('/vote', methods=['POST'])
def vote():
    name = request.form.get('name')
    option = request.form.get('option')

    # Basic validation
    if not name or option not in ['A', 'B', 'C']:
        return "Invalid input. Please go back and try again.", 400

    # Remove previous vote from same user, if any
    global votes
    votes = [v for v in votes if v['name'].lower() != name.lower()]

    # Add new vote
    votes.append({"name": name, "option": option})
    return redirect(url_for('result'))

@app.route('/result')
def result():
    option_filter = request.args.get('option')
    if option_filter and option_filter not in ['A', 'B', 'C']:
        return "Invalid option filter.", 400

    # Count votes by option
    counts = {'A': 0, 'B': 0, 'C': 0}
    for v in votes:
        counts[v['option']] += 1

    # If filtered, show count for that option only
    if option_filter:
        display = f"<p>Votes for Option {option_filter}: {counts[option_filter]}</p>"
    else:
        display = "<ul>" + "".join(f"<li>Option {k}: {v} votes</li>" for k, v in counts.items()) + "</ul>"

    return f"""
    <html>
    <head><title>Poll Results</title></head>
    <body>
      <h2>Poll Results</h2>
      {display}
      <p><a href="{url_for('poll')}">Back to Poll</a></p>
    </body>
    </html>
    """

@app.route('/voter/<name>')
def voter(name):
    # Find vote by user name (case insensitive)
    found_vote = next((v for v in votes if v['name'].lower() == name.lower()), None)
    if found_vote:
        return f"<h2>{found_vote['name']}'s vote: Option {found_vote['option']}</h2><p><a href='{url_for('poll')}'>Back to Poll</a></p>"
    else:
        return f"<h2>No vote found for {name}</h2><p><a href='{url_for('poll')}'>Back to Poll</a></p>"

if __name__ == '__main__':
    app.run(debug=True)
