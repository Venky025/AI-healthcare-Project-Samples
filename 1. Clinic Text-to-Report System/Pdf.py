from fpdf import FPDF
from datetime import datetime
import math

def generate_pdf(ner_output, logo_path = None, about_doctor = ''):
    class PDF(FPDF):
        def footer(self):
                disclaimer = ("Disclaimer: This document is generated using an automated system. It is not a substitute for professional medical advice, diagnosis, or treatment without a doctor's signature.")
                self.set_y(-25)
                self.set_fill_color(0,0,0)
                self.rect(0,self.get_y(),210,30,'F')
                self.set_text_color(255,255,255)
                self.set_font("Arial", 'BI',10)
                self.set_y(self.get_y() + 5)
                self.multi_cell(0, 5, disclaimer, align ='C')
                self.set_text_color(0,0,0)

    company_name = "Clinical Summary & Prescription"
    output_path = "patient_report.pdf"
    Border = "C:/Users/venky/Desktop/Projects/Clinic chatbot/Data/Images/Background.png"
    data = {}
    vitals = {}

    for item in ner_output:
        ent = item['entities'].upper()
        word = item['word']

        if ent in ['NAME','AGE','SEX','WEIGHT','HEIGHT','PH_NUM','REG_NUM','C_NAME','B_TYPE']:
            if ent in data:
                data[ent] += ' '+ word
            else:
                data[ent] = word
        else:
            vitals[ent] = word
    consultant_name = data.get('C_NAME').title()
    #PDF Generation

    pdf = PDF()
    pdf.add_page()
    margin_pad = 15
    pdf.set_margins(margin_pad, 20 ,margin_pad)
    pdf.set_auto_page_break(True, 20)

    #header
    col_a = 40
    col_b = 110
    col_c = 60
    pdf.set_fill_color(0, 0, 0)
    pdf.rect(0, 0, 210, 23, 'F')
    pdf.set_text_color(255, 255, 255)
    #header row 1
    pdf.set_xy(5, 2)
    if logo_path:
        pdf.image(logo_path, x =5, y =2, w = col_a -5, h =18)
    else:
        pdf.set_font('Arial', 'B', 10)
        pdf.cell(col_a, 10, " ", border = 0, ln = 0, align= 'L')
    pdf.set_xy(5 + col_a, 5)
    pdf.set_font("Arial",'B', 18)
    pdf.cell(col_b, 10, f"{company_name}", ln =0, align = 'C')
    pdf.set_xy(5+ col_a + col_b, 3)
    pdf.set_font("Arial", 'I', 10)
    # pdf.multi_cell(col_c - 10, 5, f"{consultant_name}\n{about_doctor}", border = 0, align = 'L')
    
    doctor_lines = []
    if consultant_name:
        doctor_lines.append(consultant_name)
    if about_doctor:
        doctor_lines.append(about_doctor)

    y_pos = 3
    for line in doctor_lines:
        pdf.set_xy(5+ col_a + col_b, y_pos)
        pdf.multi_cell(col_c - 10, 5, line, border = 0, align = 'C')
        y_pos += 4
    
    pdf.set_font("Arial",'I', 10)
    pdf.set_xy(5 + col_a, 12)
    pdf.cell(col_b, 7, "Automated Report System", border = 0, ln =0, align = 'C')

    
    pdf.ln(3)
    #header row 2
    pdf.set_x(5)
    pdf.cell(col_a, 10, "", border = 0, ln = 0, align= 'L')

    pdf.set_text_color(0,0,0)
    pdf.ln(8)
    #pdf.line(10, 20, 200, 20)
    head_bottom = 23

    # patient info
    #p_info_y =pdf.get_y()
    p_info_y = head_bottom
    p_infoh = 10 + (4*8)
    pdf.set_fill_color(230, 245, 255)
    pdf.rect(10, p_info_y, 190, p_infoh, 'F')
    pdf.set_y(p_info_y)
    pdf.set_text_color(0,0,0)
    col_1= 90
    col_2 = 90
    row_h = 8
    
    pdf.set_font ('Arial', 'B', 14)
    pdf.cell(15, 10, "Patient Information")
    pdf.set_font("Arial",'', 12)
    pdf.cell(0, 10, f"Generated On : {datetime.now().strftime('%d-%m-%Y %I:%M%p')}", ln =True, align = 'R')
    pdf.set_font("Arial", '', 12)
    pdf.cell(col_1, row_h, f"Name : {data.get('NAME', '').title()}", ln = 0)
    pdf.cell(col_2, row_h, f"Registration Number : {data.get('REG_NUM')}", ln =1)
    pdf.cell(col_1, row_h, f"Sex : {data.get('SEX', '')}", ln = 0)
    pdf.cell(col_2, row_h, f"Age : {data.get('AGE', '')}", ln = 1)
    pdf.cell(col_1, row_h, f"Height : {data.get('HEIGHT', '')}",ln = 0)
    pdf.cell(col_2, row_h, f"Weight : {data.get('WEIGHT', '')}", ln = 1)
    pdf.cell(col_2, row_h, f"Blood Group : {data.get('B_TYPE', '')}", ln = 0)
    pdf.cell(col_1, row_h, f"Phone Number : +{data.get('PH_NUM', '')}", ln = 1)
    pdf.set_fill_color(255, 255, 255)
    pdf.ln(8)
    Pat_line = pdf.get_y()
    # vitals section
    full_names = {
        'NAME': 'Patient Name',
        'AGE': 'Age',
        'SEX': 'Sex',
        'HEIGHT': 'Height',
        'WEIGHT': 'Weight',
        'TEMP': 'Temperature',
        'OXYGEN': 'Oxygen Saturation',
        'HR': 'Heart Rate',
        'BP': 'Blood Pressure',
        'RR': 'Respiratory Rate',
        'HIP': 'Hip Circumference',
        'BMI': 'BMI',
        'BSA': 'BSA',
        'WAIST': 'Waist Circumference',
        'WHR': 'WHR',
        'CHEST_EXP': 'Chest Expansion',
        'INSP': 'Inspiration',
        'EXP': 'Expiration',
        'HEAD_C': 'Head Circumference',
        'CHEST_C': 'Chest Circumference',
        'MUAC': 'Mid Upper Arm Circumference',
        'ARM_SPAN': 'Arm Span',
        'USLS': 'USLS Ratio',
        'PUPIL': 'Pupil Dilation',
        'RBS': 'Random Blood Sugar',
        'SBC': 'Single Breath Count',
        'FBS': 'Fasting Blood Sugar',
        'PPBS': 'PPBS',
        'HBA1C': 'HbA1c',
        'LDL': 'LDL',
        'NEURO': 'Neurological Signs'
    }
    mapped_vitals = [(full_names.get(k, k), v) for k,v in vitals.items()]
    vitals_list = list(mapped_vitals)
    vital_y = pdf.get_y()
    line_height = 8
    vital_lines = len(vitals_list)
    rows_needed = math.ceil(vital_lines / 2)
    vital_height = (line_height * rows_needed)+10
    pdf.set_fill_color(235, 255, 235)
    pdf.rect(10, vital_y, 190, vital_height, 'F')
    pdf.set_text_color(0,0,0)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10 ,"Vitals", ln = True, align = 'C')
    pdf.set_font("Arial",'', 12)

    half = len(vitals_list) // 2 + len(vitals_list) % 2
    left_column = vitals_list[:half]
    right_column = vitals_list[half:]

    for i in range(half):
        left_Text = f"{left_column[i][0]}: {left_column[i][1]}" if i < len(left_column) else ""
        right_Text = f"{right_column[i][0]}: {right_column[i][1]}" if i < len(right_column) else ""
        pdf.cell(95, 8, left_Text, border =0)
        pdf.cell(95, 8, right_Text, ln =True)

    pdf.set_fill_color(255, 255, 255)
    views_line = pdf.get_y()
    
    footer_y = 277
    views_y = pdf.get_y()
    prescription_height = footer_y - views_y
    pdf.set_fill_color(255, 250, 230)
    col_3 = 95
    col_4 = 95
    row_h = 10
    pdf.rect( 10, views_y, 190, prescription_height, 'F')
    pdf.set_y(views_y)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(col_3, row_h, "Views and Prescription", ln = 0)
    pdf.set_font("Arial", '', 12)
    pdf.cell(col_4,row_h, f"Consultant Name: {data.get('C_NAME').title()}", ln = 1)
    pdf.ln(4)
    pdf.set_fill_color(255, 255, 255)

    pdf.line(10, Pat_line, 200, Pat_line)
    pdf.line(10, views_line, 200, views_line)
    pdf.set_draw_color(0, 0, 0)
    pdf.line(10,20,10,277)
    pdf.line(200,20,200,277)
    pdf.set_draw_color(0,0,0)


    pdf.output(output_path)
    
    return
