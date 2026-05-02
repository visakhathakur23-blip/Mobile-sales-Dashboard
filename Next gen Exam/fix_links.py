import os

files = [
    'prepare_paper.html',
    'upload_material.html',
    'check_answers.html',
    'question_paper.html',
    'preparation.html',
    'exam_result.html',
    'upcoming_exams.html',
    'manage_students.html'
]

for filename in files:
    path = f"templates/{filename}"
    if not os.path.exists(path): continue
    
    with open(path, 'r') as f:
        content = f.read()
    
    # Fix the active class bug created from the previous script
    content = content.replace('">class="active"><i', '" class="active"><i')
    
    if filename == 'check_answers.html':
        # Replace the a href buttons with functional onClick buttons
        score_btn = '<td style="padding: 1rem;"><a href="#" class="btn" style="padding: 0.5rem 1rem; font-size: 0.85rem; width: auto;">Score</a></td>'
        new_score = '<td style="padding: 1rem;"><button onclick="let s = prompt(\'Enter score out of 100 for Anjali Sharma:\', \'\'); if(s) alert(\'Score successfully recorded as \' + s + \'!\');" class="btn" style="padding: 0.5rem 1rem; font-size: 0.85rem; width: auto; border: 0; cursor: pointer;">Score</button></td>'
        content = content.replace(score_btn, new_score)
        
        edit_btn = '<td style="padding: 1rem;"><a href="#" class="btn" style="padding: 0.5rem 1rem; background: var(--surface); border: 1px solid var(--surface-border); color: var(--text-primary); font-size: 0.85rem; width: auto;">Edit Score</a></td>'
        new_edit = '<td style="padding: 1rem;"><button onclick="let s = prompt(\'Update score out of 100 for Rahul Verma:\', \'85\'); if(s) { alert(\'Score successfully updated to \' + s + \'!\'); }" class="btn" style="padding: 0.5rem 1rem; background: var(--surface); border: 1px solid var(--surface-border); color: var(--text-primary); font-size: 0.85rem; width: auto; cursor: pointer;">Edit Score</button></td>'
        content = content.replace(edit_btn, new_edit)
        
    with open(path, 'w') as f:
        f.write(content)
