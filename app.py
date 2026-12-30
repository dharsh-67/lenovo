from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)
reports = []

RECOMMENDATIONS = {
    "Odor": "Do not drink. Use another safe water source and inform the water authority.",
    "Dirty/Turbid": "Do not drink unless properly treated. Filter and then boil, or use another safe source.",
    "Leak": "Shut off the local valve if safe and contact your municipal water board.",
    "Shortage": "Check scheduled tanker timings and store covered emergency supply.",
}

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>AquaWatch - SDG 6</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 720px; margin: 30px auto; padding: 0 16px; background: #f4f8fb; color: #222; }
    h1 { color: #0077b6; margin-bottom: 4px; }
    .card { background: #fff; padding: 16px; border-radius: 8px; margin-bottom: 16px; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }
    .stats { display: flex; gap: 20px; font-weight: bold; }
    input, select, button { padding: 8px; margin: 6px 0; width: 100%; box-sizing: border-box; }
    button { background: #0077b6; color: #fff; border: none; border-radius: 4px; cursor: pointer; }
    button.small { width: auto; padding: 5px 10px; background: #2a9d8f; }
    table { width: 100%; border-collapse: collapse; margin-top: 8px; }
    th, td { border-bottom: 1px solid #ddd; padding: 8px; text-align: left; font-size: 14px; }
    .open { color: #d62828; font-weight: bold; }
    .resolved { color: #2a9d8f; font-weight: bold; }
  </style>
</head>
<body>
  <h1>AquaWatch</h1>
  <p>SDG 6: Clean Water & Sanitation — Community Issue Reporter</p>
  <div class="card stats">
    <span>Total Reports: {{ reports|length }}</span>
    <span>Open: {{ open_count }}</span>
    <span>Resolved: {{ resolved_count }}</span>
  </div>
  <div class="card">
    <h3>Submit Water Issue</h3>
    <form method="POST">
      <input name="name" placeholder="Your Name" required>
      <input name="location" placeholder="Area / Ward" required>
      <select name="issue" required>
        <option value="Odor">Bad Odor</option>
        <option value="Dirty/Turbid">Dirty / Turbid Water</option>
        <option value="Leak">Pipe Leak</option>
        <option value="Shortage">Water Shortage</option>
      </select>
      <button type="submit">Submit Report</button>
    </form>
  </div>
  <div class="card">
    <h3>Submitted Reports</h3>
    {% if reports %}
    <table>
      <tr><th>#</th><th>Location</th><th>Issue</th><th>Advice</th><th>Status</th><th>Action</th></tr>
      {% for r in reports %}
      <tr>
        <td>{{ r.id }}</td>
        <td>{{ r.location }}</td>
        <td>{{ r.issue }}</td>
        <td>{{ r.advice }}</td>
        <td class="{{ 'open' if r.status == 'Open' else 'resolved' }}">{{ r.status }}</td>
        <td>
          {% if r.status == 'Open' %}
          <form method="POST" action="/resolve/{{ r.id }}" style="margin:0;">
            <button class="small" type="submit">Mark Resolved</button>
          </form>
          {% else %}Done{% endif %}
        </td>
      </tr>
      {% endfor %}
    </table>
    {% else %}
      <p>No reports submitted yet.</p>
    {% endif %}
  </div>
</body>
</html>"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        issue = request.form["issue"]
        reports.append({
            "id": len(reports) + 1,
            "name": request.form["name"],
            "location": request.form["location"],
            "issue": issue,
            "status": "Open",
            "advice": RECOMMENDATIONS.get(issue, "Avoid using until tested."),
        })
        return redirect(url_for("index"))
    open_count = sum(1 for r in reports if r["status"] == "Open")
    return render_template_string(HTML, reports=reports, open_count=open_count, resolved_count=len(reports) - open_count)

@app.route("/resolve/<int:report_id>", methods=["POST"])
def resolve(report_id):
    for r in reports:
        if r["id"] == report_id:
            r["status"] = "Resolved"
            break
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)



