from lxml import etree
import re

# Define your questions as a string
questions_text = """

Question 1: Which of the following best describes the concept of sustainability?

· A) Maximizing profits at any cost

· B) Focusing only on environmental protection

· C) Balancing environmental, economic, and social dimensions for long-term well-being

· D) Promoting rapid industrialization without regard to natural resources

Answer: C) Balancing environmental, economic, and social dimensions for long-term well-being 
Explanation: Sustainability involves ensuring that environmental, economic, and social dimensions work together to support the needs of current and future generations.


Question 2: What are the four pillars of food security?

· A) Access, stability, nutrition, preservation

· B) Availability, access, use and utilization, stability

· C) Distribution, availability, preservation, sustainability

· D) Utilization, conservation, access, quality

Answer: B) Availability, access, use and utilization, stability 
Explanation: The four pillars of food security focus on ensuring consistent food availability, access to it, proper utilization, and stability in supply.

"""

def parse_questions(text):
    # Split questions based on numbering pattern
    question_blocks = re.split(r'\d+\.\s+', text.strip())

    questions = []

    for block in question_blocks:
        if not block.strip():
            continue

        # Extract question text, options, correct answer, and explanation
        lines = block.strip().split('\n')
        question_text = lines[0].strip()

        options = []
        correct_answer = None
        explanation = None

        for line in lines[1:]:
            line = line.strip()
            if line.startswith('o	A)') or line.startswith('o	B)') or line.startswith('o	C)') or line.startswith('o	D)'):
                options.append(line[2:].strip())  # Remove leading 'o ' and strip whitespace
            elif line.startswith('o	Correct Answer:'):
                correct_answer = line.replace('o	Correct Answer:', '').strip()
            elif line.startswith('o	Explanation:'):
                explanation = line.replace('o	Explanation:', '').strip()

        # Ensure correct answer exists in options
        if correct_answer not in options:
            print(f"Warning: The correct answer '{correct_answer}' not found in options for question: {question_text}")
            continue

        questions.append({
            'question': question_text,
            'options': options,
            'answer': correct_answer,
            'explanation': explanation
        })

    return questions

def create_qti(questions, output_path):
    qti = etree.Element("questestinterop")

    for i, q in enumerate(questions):
        item = etree.SubElement(qti, "item", ident=f"q{i+1}", title=f"Question {i+1}")
        presentation = etree.SubElement(item, "presentation")

        flow = etree.SubElement(presentation, "flow")

        material = etree.SubElement(flow, "material")
        mattext = etree.SubElement(material, "mattext")
        mattext.text = q['question']

        response_lid = etree.SubElement(flow, "response_lid", ident="response1", rcardinality="Single")
        render_choice = etree.SubElement(response_lid, "render_choice")

        for option_id, option in enumerate(q['options'], start=1):
            response_label = etree.SubElement(render_choice, "response_label", ident=f"option{option_id}")
            material = etree.SubElement(response_label, "material")
            mattext = etree.SubElement(material, "mattext")
            mattext.text = option

        resprocessing = etree.SubElement(item, "resprocessing")
        outcomes = etree.SubElement(resprocessing, "outcomes")
        decvar = etree.SubElement(outcomes, "decvar", varname="SCORE", vartype="Decimal")

        correct_resp = etree.SubElement(resprocessing, "respcondition", title="correct")
        conditionvar = etree.SubElement(correct_resp, "conditionvar")
        varequal = etree.SubElement(conditionvar, "varequal", respident="response1")

        try:
            # Correctly map the index to the option identifiers
            correct_option_id = q['options'].index(q['answer']) + 1
            varequal.text = f"option{correct_option_id}"
        except ValueError as e:
            print(f"Error: Correct answer '{q['answer']}' not found in options for question: {q['question']}")
            continue

        setvar = etree.SubElement(correct_resp, "setvar", action="Set")
        # setvar.text = "100"
        setvar.text = "0.5"


        displayfeedback = etree.SubElement(correct_resp, "displayfeedback", feedbacktype="Response", linkrefid="correct_fb")

        incorrect_resp = etree.SubElement(resprocessing, "respcondition", title="incorrect")
        conditionvar_incorrect = etree.SubElement(incorrect_resp, "conditionvar")
        other = etree.SubElement(conditionvar_incorrect, "other")

        setvar_incorrect = etree.SubElement(incorrect_resp, "setvar", action="Set")
        setvar_incorrect.text = "0"

        displayfeedback_incorrect = etree.SubElement(incorrect_resp, "displayfeedback", feedbacktype="Response", linkrefid="incorrect_fb")

        # Feedback elements
        itemfeedback_correct = etree.SubElement(item, "itemfeedback", ident="correct_fb")
        flow_mat_correct = etree.SubElement(itemfeedback_correct, "flow_mat")
        material_correct = etree.SubElement(flow_mat_correct, "material")
        mattext_correct = etree.SubElement(material_correct, "mattext")
        mattext_correct.text = "Correct!"

        itemfeedback_incorrect = etree.SubElement(item, "itemfeedback", ident="incorrect_fb")
        flow_mat_incorrect = etree.SubElement(itemfeedback_incorrect, "flow_mat")
        material_incorrect = etree.SubElement(flow_mat_incorrect, "material")
        mattext_incorrect = etree.SubElement(material_incorrect, "mattext")
        mattext_incorrect.text = q['explanation'] or "Incorrect, please review the explanation."

    tree = etree.ElementTree(qti)
    with open(output_path, 'wb') as f:
        tree.write(f, pretty_print=True, xml_declaration=True, encoding='UTF-8')

# Example usage
questions = parse_questions(questions_text)
qti_file = 'questions.qti'    # Output QTI file path

create_qti(questions, qti_file)
