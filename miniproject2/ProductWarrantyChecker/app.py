from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Sample warranty data (product: warranty period)
warranty_data = {
    "ABC123": "2 years",
    "XYZ789": "1 year",
    "LMN456": "3 years",
    "ProductA": "5 years",
    "ProductB": "6 months"
}

# Form page for serial input
check_warranty_form = """
<!DOCTYPE html>
<html>
<head><title>Check Warranty</title></head>
<body>
  <h2>Product Warranty Checker</h2>
  <form method="POST" action="{{ url_for('check_warranty') }}">
    <label>Enter Product Serial:
      <input type="text" name="serial" required>
    </label>
    <input type="submit" value="Check Warranty">
  </form>
  <br>
  <a href="{{ url_for('list_products') }}">View Products Warranty</a>
</body>
</html>
"""

# Warranty result display template
warranty_result_html = """
<!DOCTYPE html>
<html>
<head><title>Warranty Result</title></head>
<body>
  <h2>Warranty Info for Serial: {{ serial }}</h2>
  {% if warranty %}
    <p>Warranty Period: <strong>{{ warranty }}</strong></p>
  {% else %}
    <p><em>No warranty information found for this serial.</em></p>
  {% endif %}
  <br>
  <a href="{{ url_for('check_warranty') }}">Check Another Serial</a>
</body>
</html>
"""

# Listing all products and warranties
products_list_html = """
<!DOCTYPE html>
<html>
<head><title>Products Warranty</title></head>
<body>
  <h2>Products Warranty List</h2>
  <ul>
    {% for product, warranty in warranty_data.items() %}
      <li><a href="{{ url_for('warranty_product', product=product) }}">{{ product }}</a>: {{ warranty }}</li>
    {% endfor %}
  </ul>
  <br>
  <a href="{{ url_for('check_warranty') }}">Check Warranty by Serial</a>
</body>
</html>
"""

@app.route('/check-warranty', methods=['GET', 'POST'])
def check_warranty():
    if request.method == 'POST':
        serial = request.form.get('serial').strip()
        # Redirect to query param result page
        return redirect(url_for('result', serial=serial))
    # GET shows form
    return render_template_string(check_warranty_form)

@app.route('/result')
def result():
    serial = request.args.get('serial', '').strip()
    warranty = warranty_data.get(serial)
    return render_template_string(warranty_result_html, serial=serial, warranty=warranty)

@app.route('/warranty/<product>')
def warranty_product(product):
    warranty = warranty_data.get(product)
    if warranty:
        return f"""
        <html><body>
        <h2>Warranty for {product}</h2>
        <p>Warranty Period: <strong>{warranty}</strong></p>
        <a href="{url_for('list_products')}">Back to Products List</a>
        </body></html>
        """
    else:
        return f"""
        <html><body>
        <h2>No warranty information found for {product}</h2>
        <a href="{url_for('list_products')}">Back to Products List</a>
        </body></html>
        """

@app.route('/products')
def list_products():
    return render_template_string(products_list_html, warranty_data=warranty_data)

if __name__ == '__main__':
    app.run(debug=True)
