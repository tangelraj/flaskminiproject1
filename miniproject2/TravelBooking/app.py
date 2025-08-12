from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Booking form template
booking_form_html = """
<!DOCTYPE html>
<html>
<head><title>Travel Booking</title></head>
<body>
  <h2>Travel Booking Enquiry</h2>
  <form method="POST" action="{{ url_for('booking') }}">
    <label>Name: <input type="text" name="name" required></label><br><br>
    <label>Destination: <input type="text" name="destination" required></label><br><br>
    <label>Travel Date: <input type="date" name="travel_date" required></label><br><br>
    <input type="submit" value="Submit">
  </form>
</body>
</html>
"""

# Dummy deals data
deals_data = [
    {"destination": "paris", "deal": "20% off on Eiffel Tower tour"},
    {"destination": "paris", "deal": "Free Seine River cruise"},
    {"destination": "london", "deal": "Discount on London Eye tickets"},
    {"destination": "new york", "deal": "Broadway show discounts"},
]

@app.route('/booking', methods=['GET', 'POST'])
def booking():
    if request.method == 'POST':
        name = request.form.get('name')
        destination = request.form.get('destination')
        travel_date = request.form.get('travel_date')

        if not all([name, destination, travel_date]):
            return "Please fill all fields.", 400

        # Redirect to confirmation page with dynamic URL using name
        return redirect(url_for('booking_confirm', name=name))
    
    # GET method - show form
    return render_template_string(booking_form_html)

@app.route('/booking/confirm/<name>')
def booking_confirm(name):
    return f"""
    <html><body>
      <h2>Booking Confirmation</h2>
      <p>Thank you, <strong>{name}</strong>, for your booking enquiry.</p>
      <p>We will contact you soon!</p>
      <p><a href="{url_for('booking')}">Back to Booking Form</a></p>
    </body></html>
    """

@app.route('/deals')
def deals():
    destination = request.args.get('destination', '').lower()
    if not destination:
        return "<p>Please provide a destination query parameter, e.g. ?destination=paris</p>"

    filtered_deals = [d for d in deals_data if d['destination'] == destination]
    if not filtered_deals:
        return f"<p>No deals found for {destination.capitalize()}.</p>"

    deals_list = "<ul>" + "".join(f"<li>{deal['deal']}</li>" for deal in filtered_deals) + "</ul>"
    return f"""
    <html><body>
      <h2>Deals for {destination.capitalize()}</h2>
      {deals_list}
      <p><a href="{url_for('booking')}">Back to Booking Form</a></p>
    </body></html>
    """

if __name__ == '__main__':
    app.run(debug=True)
