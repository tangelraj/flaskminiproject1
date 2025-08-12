from flask import Flask, request, redirect, url_for, render_template_string, abort

app = Flask(__name__)

# In-memory list to store RSVPs
rsvp_list = []

# RSVP form HTML
rsvp_form_html = """
<!DOCTYPE html>
<html>
<head><title>Event RSVP</title></head>
<body>
  <h2>RSVP for the Event</h2>
  <form action="{{ url_for('rsvp_confirm') }}" method="POST">
    <label>Name: <input type="text" name="name" required></label><br><br>
    <label>Email: <input type="email" name="email" required></label><br><br>
    <label>Attending:
      <select name="attending" required>
        <option value="">Select</option>
        <option value="yes">Yes</option>
        <option value="no">No</option>
      </select>
    </label><br><br>
    <input type="submit" value="Submit RSVP">
  </form>
</body>
</html>
"""

@app.route('/rsvp')
def rsvp():
    return render_template_string(rsvp_form_html)

@app.route('/rsvp-confirm', methods=['POST'])
def rsvp_confirm():
    name = request.form.get('name')
    email = request.form.get('email')
    attending = request.form.get('attending')

    if not (name and email and attending in ['yes', 'no']):
        abort(400, description="Please provide valid name, email, and attending status.")

    # Save RSVP
    rsvp_list.append({
        'name': name,
        'email': email,
        'attending': attending
    })
    return redirect(url_for('thank_you', name=name))

@app.route('/thank-you/<name>')
def thank_you(name):
    return f"""
    <html>
    <head><title>Thank You</title></head>
    <body>
      <h2>Thank you, {name}, for your RSVP!</h2>
      <p><a href="{url_for('rsvp')}">Back to RSVP form</a></p>
      <p><a href="{url_for('list_guests')}">View Attendees</a></p>
    </body>
    </html>
    """

@app.route('/guests')
def list_guests():
    attending_filter = request.args.get('attending', '').lower()
    if attending_filter == 'yes':
        filtered = [guest for guest in rsvp_list if guest['attending'] == 'yes']
    else:
        filtered = rsvp_list

    if filtered:
        guests_html = "".join(
            f"<li>{guest['name']} ({guest['email']}) - Attending: {guest['attending'].capitalize()}</li>"
            for guest in filtered
        )
    else:
        guests_html = "<li>No guests found.</li>"

    return f"""
    <html>
    <head><title>Guest List</title></head>
    <body>
      <h2>Event Guests</h2>
      <ul>{guests_html}</ul>
      <p><a href="{url_for('rsvp')}">RSVP Now</a></p>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)
