"""SmartEd PDF Report Generator - Professional Format"""

from datetime import datetime


def generate_pdf_report(answers, grade, student_name, ai_suggestions=None):
    """Generate a professional single-page PDF report."""
    from fpdf import FPDF
    
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=False)  # Prevent page breaks
    
    # Status determination
    if grade >= 15:
        status, status_color = "EXCELLENT", (34, 197, 94)
    elif grade >= 12:
        status, status_color = "GOOD", (59, 130, 246)
    elif grade >= 10:
        status, status_color = "SATISFACTORY", (234, 179, 8)
    else:
        status, status_color = "NEEDS IMPROVEMENT", (239, 68, 68)
    
    # === HEADER ===
    pdf.set_fill_color(79, 70, 229)
    pdf.rect(0, 0, 210, 40, 'F')
    pdf.set_text_color(255, 255, 255)
    pdf.set_font('Helvetica', 'B', 24)
    pdf.set_y(12)
    pdf.cell(0, 10, 'SmartEd Academic Report', align='C')
    pdf.set_font('Helvetica', '', 11)
    pdf.set_y(25)
    pdf.cell(0, 8, 'AI-Powered Student Performance Analysis', align='C')
    
    # === STUDENT INFO BAR ===
    pdf.set_y(48)
    pdf.set_fill_color(248, 250, 252)
    pdf.rect(15, 48, 180, 18, 'F')
    pdf.set_draw_color(229, 231, 235)
    pdf.rect(15, 48, 180, 18, 'D')
    pdf.set_y(52)
    pdf.set_text_color(60, 60, 60)
    pdf.set_font('Helvetica', 'B', 11)
    pdf.set_x(20)
    pdf.cell(25, 7, 'Student:', 0, 0)
    pdf.set_font('Helvetica', '', 11)
    name_str = str(student_name) if student_name else 'Anonymous'
    pdf.cell(55, 7, name_str, 0, 0)
    pdf.set_font('Helvetica', 'B', 11)
    pdf.cell(20, 7, 'Date:', 0, 0)
    pdf.set_font('Helvetica', '', 11)
    pdf.cell(0, 7, datetime.now().strftime('%B %d, %Y'), 0, 0)
    
    # === GRADE RESULT BOX ===
    pdf.set_y(78)
    pdf.set_fill_color(*status_color)
    pdf.rect(15, 75, 180, 32, 'F')
    pdf.set_text_color(255, 255, 255)
    pdf.set_font('Helvetica', 'B', 28)
    pdf.set_y(80)
    pdf.cell(0, 12, f'Predicted Grade: {grade:.1f} / 20', align='C')
    pdf.set_font('Helvetica', 'B', 13)
    pdf.set_y(94)
    pdf.cell(0, 8, status, align='C')
    
    
    studytime_map = {1: '<2 hours', 2: '2-5 hours', 3: '5-10 hours', 4: '>10 hours'}
    gender = 'Male' if answers.get('sex') == 'M' else 'Female'
    study = studytime_map.get(answers.get('studytime', 2), '2-5 hours')
    internet = 'Yes' if answers.get('internet') == 'yes' else 'No'
    famsup = 'Yes' if answers.get('famsup') == 'yes' else 'No'
    
    pdf.cell(95, 6, f"Age: {answers.get('age', 'N/A')} years", 0, 0)
    pdf.cell(0, 6, f"Gender: {gender}", 0, 1)
    pdf.cell(95, 6, f"Study Time: {study}/week", 0, 0)
    pdf.cell(0, 6, f"Absences: {answers.get('absences', 0)} days", 0, 1)
    pdf.cell(95, 6, f"Past Failures: {answers.get('failures', 0)}", 0, 0)
    pdf.cell(0, 6, f"Internet Access: {internet}", 0, 1)
    pdf.cell(0, 6, f"Family Support: {famsup}", 0, 1)
    
    # === GRADE PROGRESSION ===
    pdf.ln(3)
    pdf.set_text_color(79, 70, 229)
    pdf.set_font('Helvetica', 'B', 12)
    pdf.cell(0, 8, 'GRADE PROGRESSION', ln=True)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(4)
    
    g1, g2 = answers.get('G1', 12), answers.get('G2', 12)
    pdf.set_text_color(60, 60, 60)
    pdf.set_font('Helvetica', '', 10)
    pdf.cell(60, 6, f'Period 1 (G1): {g1}/20', 0, 0)
    pdf.cell(60, 6, f'Period 2 (G2): {g2}/20', 0, 0)
    pdf.cell(0, 6, f'Final (G3): {grade:.1f}/20', 0, 1)

    # === FACTORS CONSIDERED ===
    pdf.ln(4)
    pdf.set_text_color(79, 70, 229)
    pdf.set_font('Helvetica', 'B', 12)
    pdf.cell(0, 8, 'FACTORS CONSIDERED', ln=True)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(4)
    pdf.set_text_color(60, 60, 60)
    pdf.set_font('Helvetica', '', 10)
    pdf.multi_cell(0, 5, "- Attendance\n- Quiz scores and assignment grades\n- Study habits\n- Family support\n- Previous academic performance\n- Lifestyle factors")
    
    # === AI RECOMMENDATIONS ===
    pdf.ln(5)
    pdf.set_text_color(79, 70, 229)
    pdf.set_font('Helvetica', 'B', 12)
    pdf.cell(0, 8, 'AI RECOMMENDATIONS (Llama 3.2)', ln=True)
    pdf.set_draw_color(79, 70, 229)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(5)
    
    pdf.set_text_color(60, 60, 60)
    pdf.set_font('Helvetica', '', 9)
    
    if ai_suggestions:
        # Clean up markdown and format for PDF
        clean = ai_suggestions.replace('**', '').replace('*', '').strip()
        
        # Split into lines and format properly
        lines = clean.split('\n')
        for line in lines:
            line = line.strip()
            if line:
                # Handle numbered lists
                if line[0].isdigit() and len(line) > 2 and line[1] in '.):':
                    pdf.set_font('Helvetica', 'B', 9)
                    pdf.cell(10, 5, line[:2], 0, 0)
                    pdf.set_font('Helvetica', '', 9)
                    pdf.multi_cell(170, 5, line[2:].strip())
                else:
                    pdf.multi_cell(180, 5, line)
                pdf.ln(1)
    else:
        pdf.cell(0, 5, '1. Increase weekly study time for better academic performance.', ln=True)
        pdf.ln(1)
        pdf.cell(0, 5, '2. Maintain regular class attendance to stay on track.', ln=True)
        pdf.ln(1)
        pdf.cell(0, 5, '3. Seek help from teachers or tutors when facing difficulties.', ln=True)
    
    # === FOOTER ===
    pdf.set_y(-25)
    pdf.set_font('Helvetica', 'I', 8)
    pdf.set_text_color(128, 128, 128)
    pdf.cell(0, 5, f'Generated: {datetime.now().strftime("%B %d, %Y at %H:%M")}', align='C', ln=True)
    pdf.cell(0, 5, 'SmartEd - AI-Powered Student Performance Predictor | COMSATS University', align='C')
    
    return bytes(pdf.output())
