from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Sample courses data
courses_data = [
    {"code": "CS101", "name": "Intro to Computer Science", "dept": "CS"},
    {"code": "CS102", "name": "Data Structures", "dept": "CS"},
    {"code": "MATH101", "name": "Calculus I", "dept": "Math"},
    {"code": "PHY101", "name": "Physics I", "dept": "Physics"},
]

# Courses list page with optional filtering by dept
courses_html = """
<!DOCTYPE html>
<html>
<head><title>Courses</title></head>
<body>
  <h2>Available Courses</h2>
  <form method="GET" action="{{ url_for('courses') }}">
    <label>Filter by Department:
      <input type="text" name="dept" value="{{ request.args.get('dept', '') }}">
    </label>
    <input type="submit" value="Filter">
  </form>
  <br>
  <table border="1" cellpadding="5" cellspacing="0">
    <thead><tr><th>Code</th><th>Name</th><th>Department</th></tr></thead>
    <tbody>
      {% for c in courses %}
      <tr><td>{{ c.code }}</td><td>{{ c.name }}</td><td>{{ c.dept }}</td></tr>
      {% endfor %}
    </tbody>
  </table>
  <br>
  <a href="{{ url_for('register') }}">Register for a Course</a>
</body>
</html>
"""

# Registration form
register_form_html = """
<!DOCTYPE html>
<html>
<head><title>Register</title></head>
<body>
  <h2>Course Registration</h2>
  <form method="POST" action="{{ url_for('register') }}">
    <label>Student Name: <input type="text" name="student_name" required></label><br><br>
    <label>Course Code: <input type="text" name="course_code" required></label><br><br>
    <input type="submit" value="Register">
  </form>
  <br>
  <a href="{{ url_for('courses') }}">Back to Courses</a>
</body>
</html>
"""

@app.route('/courses')
def courses():
    dept_filter = request.args.get('dept', '').strip().lower()
    if dept_filter:
        filtered_courses = [c for c in courses_data if c['dept'].lower() == dept_filter]
    else:
        filtered_courses = courses_data
    return render_template_string(courses_html, courses=filtered_courses)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        student_name = request.form.get('student_name')
        course_code = request.form.get('course_code')
        # Here you can add logic to save registration details
        return redirect(url_for('confirm_registration', name=student_name))
    return render_template_string(register_form_html)

@app.route('/confirm-registration/<name>')
def confirm_registration(name):
    return f"""
    <html><body>
      <h2>Registration Confirmed</h2>
      <p>Thank you, <strong>{name}</strong>, for registering for the course.</p>
      <p><a href="{url_for('courses')}">Back to Courses</a></p>
    </body></html>
    """

if __name__ == '__main__':
    app.run(debug=True)
