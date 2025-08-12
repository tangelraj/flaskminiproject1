from flask import Flask, request, redirect, url_for, render_template_string, abort

app = Flask(__name__)

# In-memory storage for applications
applications = []

# Application form HTML
application_form_html = """
<!DOCTYPE html>
<html>
<head><title>Job Application Form</title></head>
<body>
  <h2>Apply for a Job</h2>
  <form action="{{ url_for('submit_application') }}" method="POST">
    <label>Name: <input type="text" name="name" required></label><br><br>
    <label>Email: <input type="email" name="email" required></label><br><br>
    <label>Position: <input type="text" name="position" required></label><br><br>
    <input type="submit" value="Submit Application">
  </form>
</body>
</html>
"""

# Application status page HTML
application_status_html = """
<!DOCTYPE html>
<html>
<head><title>Application Status</title></head>
<body>
  <h2>Application Received!</h2>
  <p>Thank you for applying. We will get back to you soon.</p>
  <p><a href="{{ url_for('apply') }}">Submit another application</a></p>
  <p><a href="{{ url_for('list_applications') }}">View all applications</a></p>
</body>
</html>
"""

@app.route('/apply')
def apply():
    return render_template_string(application_form_html)

@app.route('/submit-application', methods=['POST'])
def submit_application():
    name = request.form.get('name')
    email = request.form.get('email')
    position = request.form.get('position')

    if not (name and email and position):
        abort(400, description="All fields are required.")
    
    applications.append({
        "name": name,
        "email": email,
        "position": position
    })
    return redirect(url_for('application_status'))

@app.route('/application-status')
def application_status():
    return render_template_string(application_status_html)

@app.route('/applications')
def list_applications():
    position_filter = request.args.get('position', '').lower()
    if position_filter:
        filtered_apps = [app for app in applications if app['position'].lower() == position_filter]
    else:
        filtered_apps = applications
    
    if filtered_apps:
        app_list_html = "".join(
            f"<li><strong>{app['name']}</strong> ({app['email']}): {app['position']}</li>"
            for app in filtered_apps
        )
    else:
        app_list_html = "<li>No applications found.</li>"
    
    return f"""
    <html>
    <head><title>Applications</title></head>
    <body>
      <h2>Job Applications</h2>
      <ul>{app_list_html}</ul>
      <p><a href="{url_for('apply')}">Apply for a job</a></p>
    </body>
    </html>
    """

@app.route('/applicant/<name>')
def applicant(name):
    matched = [app for app in applications if app['name'].lower() == name.lower()]
    if not matched:
        return f"<h2>No application found for {name}</h2><p><a href='{url_for('apply')}'>Apply now</a></p>"
    
    details = matched[0]
    return f"""
    <html>
    <head><title>Applicant: {details['name']}</title></head>
    <body>
      <h2>Application Details for {details['name']}</h2>
      <p><strong>Email:</strong> {details['email']}</p>
      <p><strong>Position:</strong> {details['position']}</p>
      <p><a href="{url_for('list_applications')}">Back to Applications</a></p>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)
