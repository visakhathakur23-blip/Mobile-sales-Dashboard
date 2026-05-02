import re

app_path = "app.py"

with open(app_path, "r") as f:
    app_text = f.read()

# Replace the check_answers route
route_orig = """@app.route('/check_answers')
def check_answers():
    if session.get('userType') != 'admin': return redirect(url_for('login'))
    return render_template('check_answers.html', username=session.get('username'))"""

new_routes = """
student_answers = {
    "anjali": { "id": "anjali", "name": "Anjali Sharma", "subject": "Mathematics", "time": "2 Hours Ago", "score": None },
    "rahul": { "id": "rahul", "name": "Rahul Verma", "subject": "Physics", "time": "Yesterday", "score": 85 }
}

@app.route('/update_score', methods=['POST'])
def update_score():
    if session.get('userType') != 'admin': return {"status": "unauthorized"}
    import json
    data = request.json
    student_id = data.get('student_id')
    score = data.get('score')
    
    if student_id in student_answers:
        student_answers[student_id]['score'] = score
        
    return {"status": "success"}

@app.route('/check_answers')
def check_answers():
    if session.get('userType') != 'admin': return redirect(url_for('login'))
    return render_template('check_answers.html', username=session.get('username'), answers=student_answers.values())
"""

if "student_answers =" not in app_text:
    app_text = app_text.replace(route_orig, new_routes)
    with open(app_path, "w") as f:
        f.write(app_text)

# Update check_answers.html
html_path = "templates/check_answers.html"
with open(html_path, "r") as f:
    html = f.read()

# Replace the table part
start = html.find('<table style="width: 100%; border-collapse: collapse; text-align: left;">')
end = html.find('</table>') + 8

new_table = """<table style="width: 100%; border-collapse: collapse; text-align: left;">
        <thead>
            <tr style="border-bottom: 1px solid var(--surface-border);">
                <th style="padding: 1rem;">Student Name</th>
                <th style="padding: 1rem;">Subject</th>
                <th style="padding: 1rem;">Submitted At</th>
                <th style="padding: 1rem;">Status</th>
                <th style="padding: 1rem;">Action</th>
            </tr>
        </thead>
        <tbody>
            {% for ans in answers %}
            <tr style="border-bottom: 1px solid var(--surface-border);">
                <td style="padding: 1rem;">{{ ans.name }}</td>
                <td style="padding: 1rem;">{{ ans.subject }}</td>
                <td style="padding: 1rem;">{{ ans.time }}</td>
                
                {% if ans.score is none %}
                <td id="{{ ans.id }}-status" style="padding: 1rem; color: #f59e0b; font-weight: 600;">Pending Score</td>
                <td style="padding: 1rem;">
                    <button onclick="updateScore('{{ ans.id }}', '{{ ans.name }}', '')" class="btn" style="padding: 0.5rem 1rem; font-size: 0.85rem; width: auto; border: 0; cursor: pointer;">Score</button>
                </td>
                {% else %}
                <td id="{{ ans.id }}-status" style="padding: 1rem; color: #10b981; font-weight: 600;">Scored ({{ ans.score }}/100)</td>
                <td style="padding: 1rem;">
                    <button onclick="updateScore('{{ ans.id }}', '{{ ans.name }}', '{{ ans.score }}')" class="btn" style="padding: 0.5rem 1rem; background: var(--surface); border: 1px solid var(--surface-border); color: var(--text-primary); font-size: 0.85rem; width: auto; cursor: pointer;">Edit Score</button>
                </td>
                {% endif %}
            </tr>
            {% endfor %}
        </tbody>
    </table>
    
    <script>
    function updateScore(studentId, studentName, currentScore) {
        let msg = currentScore ? 'Update score out of 100 for ' + studentName + ':' : 'Enter score out of 100 for ' + studentName + ':';
        let s = prompt(msg, currentScore);
        
        if (s !== null && s.trim() !== '') {
            // Send to backend
            fetch('/update_score', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ student_id: studentId, score: s })
            })
            .then(response => response.json())
            .then(data => {
                if(data.status === 'success') {
                    window.location.reload(); // Reload immediately so it securely visually reflects the new server state
                } else {
                    alert('Error saving score.');
                }
            });
        }
    }
    </script>"""

if start != -1 and end != -1:
    new_html = html[:start] + new_table + html[end:]
    with open(html_path, "w") as f:
        f.write(new_html)
