from flask import Flask, request, render_template_string, session, redirect
import csv
import urllib.request
import json
from werkzeug.security import generate_password_hash, check_password_hash
SHEET_URL = "https://script.google.com/macros/s/AKfycbyUj8U3Ehoq4VW5hkNPs4kuOB9kWZcbaaalIGwUQ-iFAkgQOXOvzPRYMfa6ZyL8RPSF/exec"
app = Flask(__name__)
app.secret_key = "bungoma-lacrosse-secret-change-me"
ANNOUNCEMENTS = [
    "Welcome to Bungoma Lacrosse Club! Training updates will appear here.",
    "Bring water and arrive 15 minutes early for training.",
]

HTML = """
<html><head><title>Bungoma Lacrosse Club</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{font-family:Arial;background:#f4f7f5;margin:0}
header{background:linear-gradient(90deg,#0a7a42,#0b4db3,#d92027);color:white;padding:16px;position:sticky;top:0}
nav{max-width:900px;margin:auto;display:flex;justify-content:space-between;flex-wrap:wrap}
nav a{color:white;text-decoration:none;font-weight:bold;margin:4px}
.hero{background:linear-gradient(rgba(0,0,0,0.6),rgba(0,0,0,0.6)),url("https://raw.githubusercontent.com/makj00774-ship-it/bungoma/main/IMG-20261109-WA0006.jpg");background-size:cover;background-position:center;color:white;padding:80px 20px;text-align:center}
.hero h1{font-size:36px}
.box{max-width:900px;margin:auto;padding:20px}
.card{background:white;padding:16px;border-radius:14px;margin:12px 0;box-shadow:0 2px 8px rgba(0,0,0,.08);border-top:6px solid #0a7a42}
.card.red{border-top-color:#d92027}.card.blue{border-top-color:#0b4db3}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}
.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px}
.gallery div{background:#ddd;height:120px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:bold}
table{width:100%;border-collapse:collapse;background:white;border-radius:10px;overflow:hidden}
th,td{padding:10px;border-bottom:1px solid #eee;text-align:left} th{background:#111;color:white}
input,select,textarea{width:100%;padding:11px;margin:6px 0;border:1px solid #ccc;border-radius:10px}
button{background:#0a7a42;color:white;padding:13px;border:none;border-radius:30px;width:100%;font-size:18px;cursor:pointer}
footer{background:#111;color:white;text-align:center;padding:18px}
.burger{display:none;background:none;font-size:28px;padding:0;cursor:pointer}
@media(max-width:700px){.hero h1{font-size:28px;line-height:1.2}nav{flex-wrap:nowrap}nav b{font-size:16px}.burger{display:block}nav{position:relative}#menu{display:none;position:absolute;top:55px;right:10px;background:#0a5c2e;padding:15px;border-radius:10px;z-index:9}#menu.open{display:block}#menu a{display:block;margin:12px 0}}
</style></head>
<body>
<header><nav><b>BUNGOMA LACROSSE CLUB</b><button class="burger" onclick="document.getElementById('menu').classList.toggle('open')">☰</button><div id="menu"><a href="#about">About</a><a href="#coaches">Coaches</a><a href="#fixtures">Fixtures</a><a href="#drills">Drills</a><a href="#join">Join</a><a href="/login">Login</a></div></nav></header>
<div class="hero"><h1>Fast. Skilled. Fearless. Bungoma.</h1><p>Home of Lacrosse Sixes & 10-A-Side in Bungoma. Beginners welcome!</p></div>

<div class="box" id="about"><h2>About Us</h2><div class="card"><p>Bungoma Lacrosse Club is a family. We teach young people lacrosse, discipline, teamwork and confidence. No experience needed. We give you a stick, we teach you, you play.</p><p><b>Mission:</b> Grow lacrosse in Bungoma and give youth a chance to shine.<br><b>Vision:</b> Be the best club in Kenya and send players to national team.<br><b>Values:</b> Respect, Hard Work, Teamwork, Fun.</p></div></div>

<div class="box" id="coaches"><h2>Our Coaches</h2><div class="grid">
<div class="card"><h3>Coach 1 - Head Coach</h3><p>Name: Sidney Makotsi<br>Role: Head Coach / Sixes<br>Phone: +254798828534 </p></div>
<div class="card red"><h3>Coach 2 - Assistant</h3><p>Name: Neville Nziya<br>Role: 10-A-Side / Defence<br>Phone: +254 184470092</p></div>
<div class="card blue"><h3>Coach 3 - Goalie / Fitness</h3><p>Name: Marion Lelei<br>Role: Goalies & Fitness<br>phone:+254742945523</p></div>
</div></div>
<div class="box" id="fixtures"><h2>Training & Fixtures</h2>
<table><tr><th>Day</th><th>Time</th><th>What We Do</th><th>Where</th></tr>
<tr><td>Tuesday</td><td>4pm - 6pm</td><td>Stick Skills + Dodging</td><td>Bungoma Stadium</td></tr>
<tr><td>Thursday</td><td>4pm - 6pm</td><td>Team Play - 10-A-Side</td><td>Bungoma Stadium</td></tr>
<tr><td>Saturday</td><td>9am - 12pm</td><td>Games + Sixes Tournament</td><td>Bungoma Stadium</td></tr></table>
<p><b>Next Match:</b> Bungoma vs Kakamega - Coming Soon!</p></div>

<div class="box"><h2>Gallery</h2><p>Our team in action.</p><div class="gallery"><img src="https://raw.githubusercontent.com/makj00774-ship-it/bungoma/main/IMG-20240921-WA0062.jpg" style="width:100%;height:200px;object-fit:cover;border-radius:12px"><img src="https://raw.githubusercontent.com/makj00774-ship-it/bungoma/main/IMG-20261109-WA0006.jpg" style="width:100%;height:200px;object-fit:cover;border-radius:12px"><img src="https://raw.githubusercontent.com/makj00774-ship-it/bungoma/main/IMG-20261109-WA0009.jpg" style="width:100%;height:200px;object-fit:cover;border-radius:12px"><img src="https://raw.githubusercontent.com/makj00774-ship-it/bungoma/main/IMG-20261220-WA0144.jpg" style="width:100%;height:200px;object-fit:cover;border-radius:12px"><img src="https://raw.githubusercontent.com/makj00774-ship-it/bungoma/main/IMG_20260824_184658.jpg" style="width:100%;height:200px;object-fit:cover;border-radius:12px"></div></div>
<div class="box"><h2>Watch Us Play 🎥</h2><iframe src="https://www.youtube.com/embed/1lOxgGbNx_0" style="width:100%;height:500px;border:0;border-radius:12px" allowfullscreen></iframe><p>Training in Bungoma - Fast. Skilled. Fearless.</p></div>
<div class="box"><h2>⭐ Star Player - Mirriam</h2><p><b>Mirriam in beast mode securing the MVP! 🏆</b></p><div class="gallery"><img src="https://raw.githubusercontent.com/makj00774-ship-it/bungoma/main/mirriam3.jpg" style="width:100%;height:300px;object-fit:cover;border-radius:12px"><img src="https://raw.githubusercontent.com/makj00774-ship-it/bungoma/main/mirriam2.jpg" style="width:100%;height:300px;object-fit:cover;border-radius:12px"></div><p>From Bungoma to the Africa Lacrosse Championships - our MVP. Fast. Skilled. Fearless.</p></div>
<div class="box" id="drills"><h2>Drills - Practice Games</h2>
<div class="grid">
<div class="card"><h3>⚡ Sixes: 3v2 Fast Break</h3><p>3 attackers vs 2 defenders. Shoot in 10 secs. Teaches speed.</p></div>
<div class="card red"><h3>⚡ Sixes: Pick & Roll</h3><p>Friend blocks defender, you run and shoot fast.</p></div>
<div class="card blue"><h3>⚡ Sixes: Ground Ball War</h3><p>1v1 fight for ball on ground. Winner shoots in 5 secs.</p></div>
<div class="card"><h3>🏟️ 10-A-Side: Clearing</h3><p>Goalie throws to friend, team moves ball up field.</p></div>
<div class="card red"><h3>🏟️ 10-A-Side: 6v6 Offence</h3><p>Pass 3 times, then dodge, then backdoor cut and score.</p></div>
<div class="card blue"><h3>🏟️ 10-A-Side: Face-off</h3><p>Win ball at start, run fast to score.</p></div>
<div class="card"><h3>🥍 Both: Wall Ball Daily</h3><p>50 right, 50 left, 50 quick stick. 10 mins every day.</p></div>
<div class="card red"><h3>💪 Fitness: Sprint + Stick</h3><p>Sprint 20m, cradle, shoot. Repeat 10 times.</p></div>
</div></div>

<div class="box"><h2>Fees - How Much To Join</h2><div class="grid">
<div class="card"><h3>New Player</h3><p><b>Ksh 0 - First Month Free</b><br>Try lacrosse. We lend you a stick.</p></div>
<div class="card red"><h3>Monthly Member</h3><p><b>Free / Month</b><br>All trainings + games.</p></div>
<div class="card blue"><h3>Student</h3><p><b>Free/ Month</b><br>For school / college players.</p></div>
</div><p><b>100% FREE - No payment needed. Just come and play!</b></p></div>

<div class="box"><h2>Questions New Players Ask</h2><div class="card">
<p><b>Q: I have never played, can I join?</b><br>A: Yes! Most of us started with zero.</p><br>
<p><b>Q: Do I need my own stick?</b><br>A: No. We lend you one for first month.</p><br>
<p><b>Q: What should I wear?</b><br>A: Shorts, t-shirt, sports shoes, water bottle.</p>
</div></div>

<div class="box" id="join"><h2>Join Bungoma Lacrosse Club</h2>
<div class="card">{% if not message %}<form method="POST" action="/join" id="joinForm">
<input name="name" placeholder="Full Name *" required>
<input name="phone" placeholder="Phone / WhatsApp *" required>
<input name="age" placeholder="Age *" required>
<select name="level"><option>Never Played - Beginner</option><option>Played a little</option><option>Experienced</option><option>Want to be Coach</option></select>
<select name="format"><option>Want Sixes</option><option>Want 10-A-Side</option><option>Want Both</option></select>
<select name="pos"><option>Position - Attack</option><option>Position - Midfield</option><option>Position - Defence</option><option>Position - Goalie</option><option>Position - I don't know yet</option></select>
<select name="gender"><option>Gender</option><option>Male</option><option>Female</option></select>
<input type="password" name="password" placeholder="Create Password *" required>
<button>Sign Me Up</button>
</form>
{% else %}
<div class="card"><h2>{{message}}</h2></div>
{% endif %}
</div>
<footer>© 2026 Bungoma Lacrosse Club | Green • Red • Blue | Bungoma, Kenya<br>Training: Tue & Thu 4pm, Sat 9am - Bungoma Stadium</footer>
</body></html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, message="")

@app.route("/join", methods=["GET", "POST"])
def join():
    if request.method == "GET":
        return render_template_string(HTML, message="")
    name = request.form["name"]
    phone = request.form["phone"]
    age = request.form["age"]
    level = request.form["level"]
    format = request.form["format"]
    pos = request.form["pos"]
    gender = request.form["gender"]
    password = generate_password_hash(request.form["password"])
    phone_clean = "".join([c for c in phone if c.isdigit()])[-9:]
    data = {"name": name, "phone": phone, "age": age, "level": level, "format": format, "position": pos,"gender":gender,"password":password, "phone_clean": phone_clean}
    try:
        req = urllib.request.Request(SHEET_URL, data=json.dumps(data).encode(), headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as r:
            result = json.loads(r.read().decode())
        if result.get("status") == "duplicate":
            return render_template_string(HTML, message=f"Karibu back {name}! You are already on the list.")
    except Exception as e:
        print("Sheet error:", e)
    return render_template_string(HTML, message=f"Karibu sana {name}! We saved you. Coach will contact you soon.")
@app.route("/clean")
def clean():
    try:
        with open("signups.csv") as f:
            rows = list(csv.reader(f))
    except FileNotFoundError:
        rows = []
    seen = set()
    unique = []
    for r in rows:
        if r and len(r) > 1:
            key = "".join([c for c in r[1] if c.isdigit()])[-9:]
            if key not in seen:
                seen.add(key)
                unique.append(r)
    with open("signups.csv", "w", newline="") as f:
        csv.writer(f).writerows(unique)
    return f"Cleaned! {len(rows)} -> {len(unique)} players. <a href='/signups'>Back to Signups</a>"
@app.route("/signups")
def show_signups():
    try:
        with urllib.request.urlopen(SHEET_URL, timeout=10) as r:
            rows = json.loads(r.read().decode())
    except Exception:
        rows = []
    rows = [r for r in rows if r and str(r[0]).lower() != "name"]
    html = "<h1>Bungoma Lacrosse - Signups</h1><a href='/'>Back Home</a><br><br><table border=1 cellpadding=8><tr><th>Name</th><th>Phone</th><th>Age</th><th>Level</th><th>Format</th><th>Position</th></th>Gender</th></tr>"
    for r in rows:
        html += "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
    html += "</table><p>Total: " + str(len(rows)) + " players</p>"
    return html

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        phone_clean = "".join(c for c in request.form["phone"] if c.isdigit())[-9:]
        try:
            with urllib.request.urlopen(SHEET_URL, timeout=10) as r:
                rows = json.loads(r.read().decode())
        except Exception:
            rows = []
        for r in rows:
            if len(r) > 7 and "".join(c for c in str(r[1]) if c.isdigit())[-9:] == phone_clean:
                if r[7] and check_password_hash(str(r[7]), request.form["password"]):
                    session["phone"] = phone_clean
                    session["name"] = r[0]
                    return redirect("/profile")
                return "Wrong password. <a href='/login'>Try again</a>"
        return "Phone not found. <a href='/'>Sign up first</a>"
    return "<h1>Login</h1><form method='post'><input name='phone' placeholder='Phone Number' required><br><input type='password' name='password' placeholder='Password' required><br><button>Login</button></form><p>No account? <a href='/'>Sign up</a></p>"

@app.route('/profile', methods=['GET','POST'])
def profile():
    if "phone" not in session:
        return redirect("/login")
    try:
        with urllib.request.urlopen(SHEET_URL, timeout=10) as r:
            rows = json.loads(r.read().decode())
    except Exception:
        rows = []
    me = next((r for r in rows if len(r) > 6 and "".join(c for c in str(r[1]) if c.isdigit())[-9:] == session["phone"]), None)
    if not me:
        return redirect("/login")
    if request.method == "POST":
        data = json.dumps({"action":"update","phone_clean":session["phone"],"age":request.form.get("age",""),"level":request.form.get("level",""),"format":request.form.get("format",""),"position":request.form.get("position",""),"gender":request.form.get("gender","")}).encode()
        req = urllib.request.Request(SHEET_URL, data=data, headers={"Content-Type":"application/json"})
        urllib.request.urlopen(req, timeout=10)
        return redirect("/profile")
    notices = "".join("<p>📢 " + a + "</p>" for a in ANNOUNCEMENTS)    
    return f"""
    <div style="font-family:Arial;max-width:420px;margin:40px auto;padding:24px;border-radius:16px;background:#0a5c2e;color:white">
    <h1>Karibu, {me[0]}!</h1>
    <div style="background:#fff8dc;color:#111;padding:12px;border-radius:10px;margin:12px 0">
<h3 style="margin:0">📢 Team Announcements</h3>
{notices}
</div>
    <p><b>Phone:</b> {me[1]}</p>
    <p><b>Age:</b> {me[2]}</p>
    <p><b>Level:</b> {me[3]}</p>
    <p><b>Format:</b> {me[4]}</p>
    <p><b>Position:</b> {me[5]}</p>
    <p><b>Gender:</b> {me[6]}</p>
    <h3>Edit Profile</h3>
<form method="post">
<p>Age<br><input name="age" value="{me[2]}" style="width:100%;padding:10px"></p>
<p>Level<br><input name="level" value="{me[3]}" style="width:100%;padding:10px"></p>
<p>Format<br><input name="format" value="{me[4]}" style="width:100%;padding:10px"></p>
<p>Position<br><input name="position" value="{me[5]}" style="width:100%;padding:10px"></p>
<p>Gender<br><input name="gender" value="{me[6]}" style="width:100%;padding:10px"></p>
<button style="width:100%;padding:12px;background:#ffd700;border:0;font-weight:bold">Save Changes</button>
</form>
    <p><a style="color:#ffd700" href="/">Home</a> | <a style="color:#ffd700" href="/logout">Logout</a></p>
    </div>
    """

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")
if __name__ == "__main__":
    app.run(debug=True)
