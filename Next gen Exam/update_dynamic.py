import re

app_path = "app.py"

with open(app_path, "r") as f:
    app_text = f.read()

routes_original = """@app.route('/exam_result')
def exam_result():
    if session.get('userType') != 'student': return redirect(url_for('login'))
    return render_template('exam_result.html', username=session.get('username'))

@app.route('/upcoming_exams')
def upcoming_exams():
    if session.get('userType') != 'student': return redirect(url_for('login'))
    return render_template('upcoming_exams.html', username=session.get('username'))"""

routes_new = """@app.route('/exam_result')
def exam_result():
    if session.get('userType') != 'student': return redirect(url_for('login'))
    
    results = [
        {"subject": "Computer Science", "type": "Midterm", "earned": 92, "total": 100, "grade": "A+"},
        {"subject": "Mathematics", "type": "Midterm", "earned": 85, "total": 100, "grade": "A"},
        {"subject": "Physics", "type": "Quiz 1", "earned": 20, "total": 25, "grade": "A"}
    ]
    
    total_earned = sum(r['earned'] for r in results)
    total_max = sum(r['total'] for r in results)
    overall_percentage = int((total_earned / total_max) * 100) if total_max > 0 else 0
    
    return render_template('exam_result.html', username=session.get('username'), results=results, overall=overall_percentage)

@app.route('/upcoming_exams')
def upcoming_exams():
    if session.get('userType') != 'student': return redirect(url_for('login'))
    
    exams = [
        {"subject": "Physics", "title": "Final Examination", "location": "Hall A / Online Portal", "date": "15 May 2026", "time": "10:00 AM - 01:00 PM", "color": "var(--primary)"},
        {"subject": "Chemistry", "title": "Final Examination", "location": "Hall B / Online Portal", "date": "18 May 2026", "time": "10:00 AM - 12:30 PM", "color": "#10b981"},
        {"subject": "Mathematics", "title": "Midterm", "location": "Virtual Portal", "date": "22 May 2026", "time": "09:00 AM - 11:00 AM", "color": "#f59e0b"}
    ]
    
    return render_template('upcoming_exams.html', username=session.get('username'), exams=exams)"""

if "total_earned =" not in app_text:
    app_text = app_text.replace(routes_original, routes_new)
    with open(app_path, "w") as f:
        f.write(app_text)

def update_html(filename, new_content):
    with open(f"templates/{filename}.html", "r") as f:
        html = f.read()
    
    start = html.find('<div style="margin-top: 2rem;">')
    end = html.find('</div>\\n            </div>\\n        </main>')
    if end == -1: end = html.find('</div>\n            </div>\n        </main>')
    
    if start != -1 and end != -1:
        new_html = html[:start] + new_content + "\\n" + html[end:]
        with open(f"templates/{filename}.html", "w") as f:
            f.write(new_html)

new_exam_result = """<div style="margin-top: 2rem;">
    <div style="text-align: center; margin-bottom: 2rem; padding: 2rem; background: rgba(16, 185, 129, 0.1); border-radius: 1rem; border: 1px solid rgba(16, 185, 129, 0.3);">
        <h2 style="color: #10b981; font-size: 3rem; font-weight: 700;">{{ overall }}%</h2>
        <p style="color: var(--text-primary); font-size: 1.1rem; margin-top: 0.5rem;">Overall Total Score</p>
    </div>
    <div style="overflow-x: auto;">
        <table style="width: 100%; border-collapse: collapse; text-align: left;">
            <thead>
                <tr style="border-bottom: 1px solid var(--surface-border);">
                    <th style="padding: 1rem;">Subject</th>
                    <th style="padding: 1rem;">Exam Type</th>
                    <th style="padding: 1rem;">Marks Obtained</th>
                    <th style="padding: 1rem;">Total Marks</th>
                    <th style="padding: 1rem;">Grade</th>
                </tr>
            </thead>
            <tbody>
                {% for r in results %}
                <tr style="border-bottom: 1px solid var(--surface-border); transition: background-color 0.2s ease;">
                    <td style="padding: 1rem;">{{ r.subject }}</td>
                    <td style="padding: 1rem;">{{ r.type }}</td>
                    <td style="padding: 1rem; font-weight: bold; color: #10b981;">{{ r.earned }}</td>
                    <td style="padding: 1rem;">{{ r.total }}</td>
                    <td style="padding: 1rem; font-weight: bold;">{{ r.grade }}</td>
                </tr>
                {% else %}
                <tr style="border-bottom: 1px solid var(--surface-border);">
                    <td colspan="5" style="padding: 1rem; text-align: center;">No results available yet.</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>"""

new_upcoming_exams = """<div style="margin-top: 2rem;">
    <div style="display: flex; flex-direction: column; gap: 1rem;">
        {% for exam in exams %}
        <div style="padding: 1.5rem; border-left: 4px solid {{ exam.color }}; background: rgba(255,255,255,0.02); border-radius: 0 0.5rem 0.5rem 0; border-top: 1px solid var(--surface-border); border-right: 1px solid var(--surface-border); border-bottom: 1px solid var(--surface-border); display: flex; justify-content: space-between; align-items: center; transition: transform 0.2s ease;">
            <div>
                <h4 style="font-size: 1.1rem; margin-bottom: 0.5rem;">{{ exam.title }} - {{ exam.subject }}</h4>
                <p style="color: var(--text-secondary);"><i class="fas fa-map-marker-alt" style="margin-right: 0.5rem;"></i> {{ exam.location }}</p>
            </div>
            <div style="text-align: right;">
                <p style="font-size: 1.2rem; font-weight: 700; color: {{ exam.color }}; margin-bottom: 0.25rem;">{{ exam.date }}</p>
                <p style="color: var(--text-secondary);">{{ exam.time }}</p>
            </div>
        </div>
        {% else %}
        <div style="text-align: center; padding: 2rem; color: var(--text-secondary); border: 1px dashed var(--surface-border); border-radius: 1rem;">
            No upcoming exams scheduled.
        </div>
        {% endfor %}
    </div>"""

update_html("exam_result", new_exam_result)
update_html("upcoming_exams", new_upcoming_exams)
