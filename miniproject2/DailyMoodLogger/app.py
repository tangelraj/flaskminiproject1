from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# In-memory mood logs storage (list of dicts)
mood_logs = []

# Mood logging form
log_form_html = """
<!DOCTYPE html>
<html>
<head><title>Log Your Mood</title></head>
<body>
  <h2>Daily Mood Logger</h2>
  <form method="POST" action="{{ url_for('mood_result') }}">
    <label>Name: <input type="text" name="name" required></label><br><br>
    <label>Mood: 
      <select name="mood" required>
        <option value="">Select mood</option>
        <option value="happy">Happy</option>
        <option value="sad">Sad</option>
        <option value="excited">Excited</option>
        <option value="angry">Angry</option>
        <option value="neutral">Neutral</option>
      </select>
    </label><br><br>
    <label>Reason:<br>
      <textarea name="reason" rows="3" cols="40"></textarea>
    </label><br><br>
    <input type="submit" value="Log Mood">
  </form>
  <br>
  <a href="{{ url_for('view_logs') }}">View Mood Logs</a>
</body>
</html>
"""

# Mood result page
mood_result_html = """
<!DOCTYPE html>
<html>
<head><title>Mood Logged</title></head>
<body>
  <h2>Thanks, {{ name }}!</h2>
  <p>Your mood: <strong>{{ mood }}</strong></p>
  <p>Reason: {{ reason if reason else "No reason provided" }}</p>
  <br>
  <a href="{{ url_for('log_mood') }}">Log Another Mood</a>
</body>
</html>
"""

# Thank you page
thank_you_html = """
<!DOCTYPE html>
<html>
<head><title>Thank You</title></head>
<body>
  <h2>Thank you, {{ name }}!</h2>
  <p>Your mood has been recorded.</p>
  <a href="{{ url_for('log_mood') }}">Log More Moods</a> |
  <a href="{{ url_for('view_logs') }}">View Logs</a>
</body>
</html>
"""

# View logs page
view_logs_html = """
<!DOCTYPE html>
<html>
<head><title>Mood Logs</title></head>
<body>
  <h2>Mood Logs{% if filter_mood %} - Filtered by "{{ filter_mood }}"{% endif %}</h2>
  {% if logs %}
  <table border="1" cellpadding="6" cellspacing="0">
    <tr><th>Name</th><th>Mood</th><th>Reason</th></tr>
    {% for log in logs %}
      <tr>
        <td>{{ log.name }}</td>
        <td>{{ log.mood }}</td>
        <td>{{ log.reason if log.reason else 'N/A' }}</td>
      </tr>
    {% endfor %}
  </table>
  {% else %}
    <p>No mood logs found.</p>
  {% endif %}
  <br>
  <a href="{{ url_for('log_mood') }}">Log Mood</a>
</body>
</html>
"""

@app.route('/log-mood')
def log_mood():
    return render_template_string(log_form_html)

@app.route('/mood-result', methods=['POST'])
def mood_result():
    name = request.form.get('name')
    mood = request.form.get('mood')
    reason = request.form.get('reason', '').strip()

    # Save the log
    mood_logs.append({'name': name, 'mood': mood, 'reason': reason})

    # Redirect to thank-you page
    return redirect(url_for('thank_you', name=name))

@app.route('/thank-you/<name>')
def thank_you(name):
    return render_template_string(thank_you_html, name=name)

@app.route('/logs')
def view_logs():
    filter_mood = request.args.get('mood', '').lower()
    if filter_mood:
        filtered_logs = [log for log in mood_logs if log['mood'].lower() == filter_mood]
    else:
        filtered_logs = mood_logs
    return render_template_string(view_logs_html, logs=filtered_logs, filter_mood=filter_mood)

if __name__ == '__main__':
    app.run(debug=True)
