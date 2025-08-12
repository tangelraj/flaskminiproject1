from flask import Flask, request, redirect, url_for, render_template_string, flash, get_flashed_messages

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Required for flash messages

# Sample departments list for selection
departments = ['sales', 'support', 'hr', 'marketing']

# Contact form HTML template with dynamic department default
contact_form_html = """
<!DOCTYPE html>
<html>
<head><title>Contact Us</title></head>
<body>
  <h2>Contact Us</h2>
  
  {% with messages = get_flashed_messages() %}
    {% if messages %}
      <ul style="color:green;">
      {% for msg in messages %}
        <li>{{ msg }}</li>
      {% endfor %}
      </ul>
    {% endif %}
  {% endwith %}
  
  <form method="POST" action="{{ url_for('submit') }}{% if source %}?source={{ source }}{% endif %}">
    <label>Name: <input type="text" name="name" required></label><br><br>
    <label>Email: <input type="email" name="email" required></label><br><br>
    <label>Message:<br>
      <textarea name="message" rows="5" cols="30" required></textarea>
    </label><br><br>
    <label>Department:
      <select name="department" required>
        {% for dept in departments %}
          <option value="{{ dept }}" {% if dept == default_dept %}selected{% endif %}>{{ dept.capitalize() }}</option>
        {% endfor %}
      </select>
    </label><br><br>
    <input type="submit" value="Send">
  </form>
</body>
</html>
"""

@app.route('/contact')
@app.route('/contact/<department>')
def contact(department=None):
    # Validate department if provided
    default_dept = department if department in departments else None
    source = request.args.get('source')
    return render_template_string(contact_form_html, departments=departments, default_dept=default_dept, source=source)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')
    department = request.form.get('department')
    source = request.args.get('source', 'unknown')

    if not all([name, email, message, department]):
        flash("All fields are required!")
        return redirect(url_for('contact'))

    # Here, you would normally save the data or send an email
    # For demo, just flash a thank you message including source info
    flash(f"Thanks {name}! Your message has been sent to the {department} department. (Source: {source})")
    
    # Redirect to contact page (can also be a thank you page)
    return redirect(url_for('contact'))

if __name__ == '__main__':
    app.run(debug=True)
