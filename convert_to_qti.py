
import json
import xml.etree.ElementTree as ET

def create_qti_question(question):
    item = ET.Element('item', attrib={'ident': question['question'], 'title': question['question']})
    presentation = ET.SubElement(item, 'presentation')
    material = ET.SubElement(presentation, 'material')
    ET.SubElement(material, 'mattext', attrib={'texttype': 'text/html'}).text = question['question']

    response_lid = ET.SubElement(presentation, 'response_lid', attrib={'ident': 'response1', 'rcardinality': 'Single'})
    render_choice = ET.SubElement(response_lid, 'render_choice')
    for idx, choice in enumerate(question['choices']):
        response_label = ET.SubElement(render_choice, 'response_label', attrib={'ident': f'choice_{idx}'})
        material = ET.SubElement(response_label, 'material')
        ET.SubElement(material, 'mattext', attrib={'texttype': 'text/html'}).text = choice['text']
    
    resprocessing = ET.SubElement(item, 'resprocessing')
    outcomes = ET.SubElement(resprocessing, 'outcomes')
    ET.SubElement(outcomes, 'decvar', attrib={'vartype': 'Decimal', 'defaultval': '0', 'varname': 'SCORE', 'maxvalue': '100'})

    correct_respcondition = ET.SubElement(resprocessing, 'respcondition', attrib={'title': 'correct'})
    conditionvar = ET.SubElement(correct_respcondition, 'conditionvar')
    varequal = ET.SubElement(conditionvar, 'varequal', attrib={'respident': 'response1'})
    
    feedback_correct = ET.SubElement(correct_respcondition, 'displayfeedback', attrib={'feedbacktype': 'Response', 'linkrefid': 'correct_fb'})
    feedback_incorrect = ET.SubElement(resprocessing, 'respcondition', attrib={'title': 'incorrect'})
    conditionvar_incorrect = ET.SubElement(feedback_incorrect, 'conditionvar')
    ET.SubElement(conditionvar_incorrect, 'other')
    feedback_incorrect_display = ET.SubElement(feedback_incorrect, 'displayfeedback', attrib={'feedbacktype': 'Response', 'linkrefid': 'incorrect_fb'})

    for idx, choice in enumerate(question['choices']):
        if choice['correct']:
            varequal.text = f'choice_{idx}'

    itemfeedback_correct = ET.SubElement(item, 'itemfeedback', attrib={'ident': 'correct_fb'})
    correct_material = ET.SubElement(itemfeedback_correct, 'material')
    ET.SubElement(correct_material, 'mattext', attrib={'texttype': 'text/html'}).text = "Correct!"

    itemfeedback_incorrect = ET.SubElement(item, 'itemfeedback', attrib={'ident': 'incorrect_fb'})
    incorrect_material = ET.SubElement(itemfeedback_incorrect, 'material')
    ET.SubElement(incorrect_material, 'mattext', attrib={'texttype': 'text/html'}).text = question['feedback']

    return item

def create_qti(questions):
    qti = ET.Element('questestinterop')
    assessment = ET.SubElement(qti, 'assessment', attrib={'ident': 'sample_assessment', 'title': 'Sample Assessment'})
    section = ET.SubElement(assessment, 'section', attrib={'ident': 'root_section'})

    for question in questions:
        item = create_qti_question(question)
        section.append(item)
    
    return ET.tostring(qti, encoding='utf-8').decode('utf-8')

# Load questions from a JSON file
with open('questions.json', 'r') as f:
    questions = json.load(f)

# Create QTI XML
qti_xml = create_qti(questions)

# Save QTI XML to a file
with open('questions.qti', 'w') as f:
    f.write(qti_xml)

print("QTI file created successfully.")
