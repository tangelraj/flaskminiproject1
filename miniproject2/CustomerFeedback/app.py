from flask import Flask, request, redirect, url_for, render_template_string, abort

app = Flask(__name__)

# Simple in-memory storage for feedbacks
feedback_list = []

# Feedback form HTML template
feedback_form_html = """
<!DOCTYPE html>
<html>
<head><title>Feedback Form</title></head>
<body>
  <h2>Customer Feedback Form</h2>
  <form action="{{ url_for('submit_feedback') }}" method="POST">
    <label>Name: <input type="text" name="name" required></label><br><br>
    <label>Email: <input type="email" name="email" required></label><br><br>
    <label>Message:<br><textarea name="message" rows="5" cols="40" required></textarea></label><br><br>
    <input type="submit" value="Submit Feedback">
  </form>
</body>
</html>
"""

# Thank you page HTML template
thank_you_html = """
<!DOCTYPE html>
<html>
<head><title>Thank You</title></head>
<body>
  <h2>Thank You for Your Feedback!</h2>
  <p><a href="{{ url_for('feedback_form') }}">Submit another feedback</a></p>
  <p><a href="{{ url_for('list_feedbacks') }}">View all feedbacks</a></p>
</body>
</html>
"""

@app.route('/feedback-form')
def feedback_form():
    return render_template_string(feedback_form_html)

@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')
    
    if not name or not email or not message:
        abort(400, description="All fields are required.")
    
    # Store feedback in-memory
    feedback_list.append({
        "name": name,
        "email": email,
        "message": message
    })
    return redirect(url_for('thank_you'))

@app.route('/thank-you')
def thank_you():
    return render_template_string(thank_you_html)

@app.route('/feedbacks')
def list_feedbacks():
    user_filter = request.args.get('user', '').lower()
    if user_filter:
        filtered = [fb for fb in feedback_list if fb['name'].lower() == user_filter]
    else:
        filtered = feedback_list
    
    feedback_items = ""
    if filtered:
        for fb in filtered:
            feedback_items += f"<li><strong>{fb['name']}</strong> ({fb['email']}): {fb['message']}</li>"
    else:
        feedback_items = "<li>No feedbacks found.</li>"
    
    return f"""
    <html>
    <head><title>Feedbacks</title></head>
    <body>
      <h2>Feedback List</h2>
      <ul>
        {feedback_items}
      </ul>
      <p><a href="{url_for('feedback_form')}">Submit Feedback</a></p>
    </body>
    </html>
    """

@app.route('/user/<username>')
def user_feedback(username):
    user_feedbacks = [fb for fb in feedback_list if fb['name'].lower() == username.lower()]
    if not user_feedbacks:
        return f"<h2>No feedback found for user: {username}</h2><p><a href='{url_for('feedback_form')}'>Submit Feedback</a></p>"
    
    feedback_items = "".join(f"<li>{fb['message']}</li>" for fb in user_feedbacks)
    return f"""
    <html>
    <head><title>Feedback for {username}</title></head>
    <body>
      <h2>Feedback by {username}</h2>
      <ul>{feedback_items}</ul>
      <p><a href="{url_for('feedback_form')}">Submit Feedback</a></p>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)
