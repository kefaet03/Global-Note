from flask import Flask, render_template_string
import requests

app = Flask(__name__)

TEMPLATE = '''
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>External Notes Viewer</title>
  <style>body{font-family:Arial,max-width:800px;margin:20px auto} .note{border:1px solid #ddd;padding:8px;margin:8px 0}</style>
</head>
<body>
  <h1>External Notes Viewer</h1>
  <p>Fetching from: <code>{{ api_url }}</code></p>
  {% if error %}
    <div style="color:crimson">Error: {{ error }}</div>
  {% endif %}
  <div id="notes">
    {% for n in notes %}
      <div class="note">
        <strong>#{{ n.id }} {{ n.title }}</strong> <em>({{ n.type }})</em>
        {% if n.todos %}
          <ul>{% for t in n.todos %}<li>{{ t }}</li>{% endfor %}</ul>
        {% elif n.content is iterable and n.content is not string %}
          <pre>{{ n.content | tojson(indent=2) }}</pre>
        {% else %}
          <p>{{ n.content }}</p>
        {% endif %}
      </div>
    {% endfor %}
  </div>
</body>
</html>
'''


@app.route('/')
def index():
    api_url = 'http://localhost:5000/public/api/notes'
    try:
        resp = requests.get(api_url, timeout=3)
        resp.raise_for_status()
        notes = resp.json()
        error = None
    except Exception as e:
        notes = []
        error = str(e)
    return render_template_string(TEMPLATE, notes=notes, api_url=api_url, error=error)

if __name__ == '__main__':
    app.run(port=5001, debug=True)
