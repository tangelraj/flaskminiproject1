from flask import Flask, request, redirect, url_for, render_template_string, abort

app = Flask(__name__)

# In-memory storage for bug reports
bug_reports = []
bug_id_counter = 1

# Report form HTML
report_form_html = """
<!DOCTYPE html>
<html>
<head><title>Report a Bug</title></head>
<body>
  <h2>Bug Report Form</h2>
  <form method="POST" action="{{ url_for('submit_report') }}">
    <label>Title: <input type="text" name="title" required></label><br><br>
    <label>Description:<br>
      <textarea name="description" rows="4" cols="50" required></textarea>
    </label><br><br>
    <label>Priority:
      <select name="priority" required>
        <option value="">Select Priority</option>
        <option value="low">Low</option>
        <option value="medium">Medium</option>
        <option value="high">High</option>
      </select>
    </label><br><br>
    <input type="submit" value="Submit Bug Report">
  </form>
  <br>
  <a href="{{ url_for('list_bugs') }}">View Bug Reports</a>
</body>
</html>
"""

# Bug list template
bugs_list_html = """
<!DOCTYPE html>
<html>
<head><title>Bug Reports</title></head>
<body>
  <h2>Bug Reports{% if priority_filter %} - Priority: {{ priority_filter|capitalize }}{% endif %}</h2>
  {% if bugs %}
  <ul>
    {% for bug in bugs %}
      <li><a href="{{ url_for('bug_detail', id=bug['id']) }}">{{ bug['title'] }}</a> - Priority: {{ bug['priority'].capitalize() }}</li>
    {% endfor %}
  </ul>
  {% else %}
  <p>No bug reports found.</p>
  {% endif %}
  <br>
  <a href="{{ url_for('report') }}">Submit New Bug</a>
</body>
</html>
"""

# Confirmation page
confirmation_html = """
<!DOCTYPE html>
<html>
<head><title>Report Submitted</title></head>
<body>
  <h2>Bug Report Submitted</h2>
  <p>Thank you for submitting your bug report.</p>
  <a href="{{ url_for('list_bugs') }}">View Bug Reports</a>
  <br><br>
  <a href="{{ url_for('report') }}">Submit Another Bug</a>
</body>
</html>
"""

@app.route('/report')
def report():
    return render_template_string(report_form_html)

@app.route('/submit-report', methods=['POST'])
def submit_report():
    global bug_id_counter
    title = request.form.get('title')
    description = request.form.get('description')
    priority = request.form.get('priority')

    if not (title and description and priority):
        return "All fields are required.", 400

    bug_reports.append({
        "id": bug_id_counter,
        "title": title,
        "description": description,
        "priority": priority.lower()
    })
    bug_id_counter += 1

    return redirect(url_for('report_confirm'))

@app.route('/report-confirm')
def report_confirm():
    return render_template_string(confirmation_html)

@app.route('/bugs')
def list_bugs():
    priority_filter = request.args.get('priority', '').lower()
    if priority_filter:
        filtered_bugs = [b for b in bug_reports if b['priority'] == priority_filter]
    else:
        filtered_bugs = bug_reports
    return render_template_string(bugs_list_html, bugs=filtered_bugs, priority_filter=priority_filter)

@app.route('/bug/<int:id>')
def bug_detail(id):
    bug = next((b for b in bug_reports if b['id'] == id), None)
    if not bug:
        abort(404, description="Bug report not found")

    return f"""
    <html><body>
      <h2>{bug['title']}</h2>
      <p><strong>Priority:</strong> {bug['priority'].capitalize()}</p>
      <p><strong>Description:</strong><br>{bug['description']}</p>
      <a href="{url_for('list_bugs')}">Back to Bug Reports</a>
    </body></html>
    """

if __name__ == '__main__':
    app.run(debug=True)
