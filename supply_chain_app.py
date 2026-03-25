from flask import Flask, request, redirect, url_for, render_template_string

app = Flask("LandingLog")

shipments = []

HTML = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LandingLog</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f4f6f9;
            margin: 0;
            padding: 0;
        }
        .container {
            width: 85%;
            margin: 30px auto;
        }
        h1, h2 {
            color: #1f3c88;
        }
        h1 {
            text-align: center;
        }
        .card {
            background: white;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        }
        .summary {
            display: flex;
            gap: 20px;
            justify-content: space-between;
            flex-wrap: wrap;
        }
        .summary-box {
            flex: 1;
            min-width: 180px;
            background: #eaf1ff;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
        }
        .summary-box h2 {
            margin: 0;
            font-size: 18px;
        }
        .summary-box p {
            font-size: 24px;
            font-weight: bold;
            margin: 10px 0 0;
            color: #16306d;
        }
        form {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 15px;
        }
        input, select, button {
            padding: 10px;
            font-size: 14px;
            border: 1px solid #ccc;
            border-radius: 6px;
        }
        button {
            background: #1f3c88;
            color: white;
            cursor: pointer;
            border: none;
        }
        button:hover {
            background: #16306d;
        }
        .full-width {
            grid-column: span 2;
        }
        .reset-btn {
            background: #c0392b;
            margin-top: 10px;
        }
        .reset-btn:hover {
            background: #962d22;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            background: white;
        }
        th, td {
            padding: 12px;
            border-bottom: 1px solid #ddd;
            text-align: left;
        }
        th {
            background: #1f3c88;
            color: white;
        }
        .subtitle {
            text-align: center;
            color: #555;
            margin-top: -10px;
            margin-bottom: 25px;
        }
        @media (max-width: 768px) {
            form {
                grid-template-columns: 1fr;
            }
            .full-width {
                grid-column: span 1;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>LandingLog</h1>
        <p class="subtitle">A simple shipment tracking dashboard for supply chain visibility</p>

        <div class="card summary">
            <div class="summary-box">
                <h2>Total Shipments</h2>
                <p>{{ total }}</p>
            </div>
            <div class="summary-box">
                <h2>On Time</h2>
                <p>{{ on_time }}</p>
            </div>
            <div class="summary-box">
                <h2>Delayed</h2>
                <p>{{ delayed }}</p>
            </div>
            <div class="summary-box">
                <h2>In Transit</h2>
                <p>{{ in_transit }}</p>
            </div>
        </div>

        <div class="card">
            <h2>Add Shipment</h2>
            <form method="POST" action="/add">
                <input type="text" name="supplier" placeholder="Supplier Name" required>
                <input type="text" name="shipment_id" placeholder="Shipment ID" required>
                <input type="text" name="destination" placeholder="Destination" required>
                <select name="status" required>
                    <option value="">Select Status</option>
                    <option value="On Time">On Time</option>
                    <option value="Delayed">Delayed</option>
                    <option value="In Transit">In Transit</option>
                </select>
                <button type="submit" class="full-width">Add Shipment</button>
            </form>

            <form method="POST" action="/reset">
                <button type="submit" class="reset-btn">Reset All Shipments</button>
            </form>
        </div>

        <div class="card">
            <h2>Shipment Dashboard</h2>
            <table>
                <thead>
                    <tr>
                        <th>Supplier</th>
                        <th>Shipment ID</th>
                        <th>Destination</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    {% for shipment in shipments %}
                    <tr>
                        <td>{{ shipment.supplier }}</td>
                        <td>{{ shipment.shipment_id }}</td>
                        <td>{{ shipment.destination }}</td>
                        <td>{{ shipment.status }}</td>
                    </tr>
                    {% endfor %}
                    {% if not shipments %}
                    <tr>
                        <td colspan="4">No shipments entered yet.</td>
                    </tr>
                    {% endif %}
                </tbody>
            </table>
        </div>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    total = len(shipments)
    on_time = sum(1 for s in shipments if s["status"] == "On Time")
    delayed = sum(1 for s in shipments if s["status"] == "Delayed")
    in_transit = sum(1 for s in shipments if s["status"] == "In Transit")

    return render_template_string(
        HTML,
        shipments=shipments,
        total=total,
        on_time=on_time,
        delayed=delayed,
        in_transit=in_transit
    )

@app.route("/add", methods=["POST"])
def add_shipment():
    shipment = {
        "supplier": request.form["supplier"],
        "shipment_id": request.form["shipment_id"],
        "destination": request.form["destination"],
        "status": request.form["status"]
    }
    shipments.append(shipment)
    return redirect(url_for("home"))

@app.route("/reset", methods=["POST"])
def reset():
    shipments.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
    
