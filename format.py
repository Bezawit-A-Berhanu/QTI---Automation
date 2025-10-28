from lxml import etree
import re

# Define your questions as a string
questions_text = """
 


1. Which of the following best describes sustainability governance?  

a) A regulatory framework for environmental protection only  

b) A system that integrates environmental, social, and economic goals into decision-making  

c) A corporate initiative for profit maximization  

d) A government-led effort to limit industrial expansion  

Correct Answer: b) A system that integrates environmental, social, and economic goals into decision-making  

Explanation: Sustainability governance ensures that decisions consider long-term environmental, social, and economic factors. 

  

2. What is the primary goal of the triple bottom line framework?  

a) Maximizing financial gains  

b) Enhancing shareholder value  

c) Balancing social, environmental, and economic considerations  

d) Reducing production costs  

Correct Answer: c) Balancing social, environmental, and economic considerations  

Explanation: The triple bottom line framework promotes sustainability by evaluating a company’s performance based on people, planet, and profit. 

  

3. Which of the following is an example of corporate social responsibility (CSR)?  

a) Increasing production efficiency without concern for the environment  

b) Implementing workplace policies that ensure fair wages and safe working conditions  

c) Expanding into new markets for higher profit  

d) Reducing workforce to cut operational costs  

Correct Answer: b) Implementing workplace policies that ensure fair wages and safe working conditions 
Explanation: CSR involves ethical business practices that consider the well-being of employees, society, and the environment. 

  

4. What is a key principle of intergenerational equity in sustainability?  

a) Prioritizing economic growth over environmental concerns  

b) Ensuring future generations have the same resources as present ones  

c) Reducing corporate taxes to promote business growth  

d) Limiting access to natural resources to prevent overuse  

Correct Answer: b) Ensuring future generations have the same resources as present ones  

Explanation: Intergenerational equity ensures sustainable resource use so that future generations can meet their needs. 

  

5. What role do NGOs play in sustainability governance?  

a) They enforce sustainability laws at the national level 

b) They provide oversight and advocacy to influence policy and corporate behavior  

c) They focus only on providing humanitarian aid  

d) They regulate financial institutions  

Correct Answer: b) They provide oversight and advocacy to influence policy and corporate behavior 

Explanation: NGOs influence sustainability policies by advocating for ethical and responsible practices. 

  

6. Which policy instrument is most effective in addressing carbon emissions?  

a) Voluntary environmental agreements 

b) Carbon pricing mechanisms, such as cap-and-trade and carbon taxes  

c) Tax reductions for large corporations  

d) Deregulation of energy markets  

Correct Answer: b) Carbon pricing mechanisms, such as cap-and-trade and carbon taxes  

Explanation: Carbon pricing creates financial incentives for reducing emissions. 

  

7. What is the primary objective of sustainable urban planning?  

a) Maximizing economic growth by expanding infrastructure rapidly  

b) Integrating environmental, social, and economic considerations in city development  

c) Limiting public transportation options to reduce government spending  

d) Promoting only industrial development without considering environmental impacts  

Correct Answer: b) Integrating environmental, social, and economic considerations in city development 
Explanation: Sustainable urban planning balances development with environmental protection and social well-being. 

  

8. Which governance approach is most effective for managing water-energy-food nexus challenges?  

a) A siloed approach focusing on each sector separately  

b) An integrated governance model that considers interdependencies  

c) A market-driven model without regulations  

d) Relying solely on technological advancements  

Correct Answer: b) An integrated governance model that considers interdependencies  

Explanation: The water-energy-food nexus requires a holistic approach to balance resource use and sustainability. 

  

9. Which of the following is a challenge in implementing sustainability policies?  

a) Lack of available technology  

b) Political and economic barriers  

c) Absence of international cooperation  

d) All of the above  

Correct Answer: d) All of the above  

Explanation: Sustainability policy implementation faces multiple challenges, including politics, technology, and cooperation issues. 

  

10. What is a key characteristic of adaptive governance in sustainability?  

a) Rigid and centralized decision-making structures  

b) Flexibility in responding to emerging environmental and social issues  

c) Exclusive reliance on government regulations  

d) Prioritizing short-term economic growth over long-term sustainability  

Correct Answer: b) Flexibility in responding to emerging environmental and social issues  

Explanation: Adaptive governance adjusts policies and strategies based on new sustainability challenges and data. 

   

11. A company wants to adopt a sustainability strategy but is facing resistance from its shareholders who prioritize short-term profits. What approach can the company take to align sustainability with financial goals?  

a) Ignore sustainability and focus on profit maximization  

b) Use ESG metrics to demonstrate long-term financial benefits of sustainability  

c) Reduce employee wages to fund sustainability programs  

d) Delay sustainability initiatives until shareholders agree  

Correct Answer: b) Use ESG metrics to demonstrate long-term financial benefits of sustainability 
Explanation: ESG metrics help show that sustainable practices contribute to long-term value creation. 

  

12. A city experiencing rapid population growth is struggling with waste management. What strategy should policymakers prioritize?  

a) Build more landfills without considering waste reduction strategies  

b) Implement a circular economy model with waste reduction and recycling programs  

c) Rely solely on voluntary participation in recycling  

d) Export waste to another region  

Correct Answer: b) Implement a circular economy model with waste reduction and recycling programs 
Explanation: A circular economy minimizes waste through recycling and reusing materials. 

  

13. A government is trying to promote renewable energy adoption but is struggling with resistance from fossil fuel industries. What is the best policy tool to encourage the transition?  

a) Provide subsidies and tax incentives for renewable energy projects  

b) Increase funding for fossil fuel extraction  

c) Wait for the market to shift naturally  

d) Ban all fossil fuel production immediately  

Correct Answer: a) Provide subsidies and tax incentives for renewable energy projects  

Explanation: Incentives make renewable energy investments more attractive and accelerate transition. 

 

14. What is the primary goal of the Paris Agreement? 

a) To eliminate all greenhouse gas emissions immediately 

b) To limit global warming to well below 2°C, preferably 1.5°C above pre-industrial levels 

c) To replace all fossil fuel industries worldwide 

d) To impose trade restrictions on non-signatory countries 

Correct Answer: b) To limit global warming to well below 2°C, preferably 1.5°C above pre-industrial levels 
Explanation: The Paris Agreement aims to mitigate climate change by reducing emissions. 

 

15. Which of the following is a key element of the circular economy? 
a) Linear consumption model 
b) Waste prevention and product life cycle extension 
c) Unlimited resource extraction 
d) Exclusive focus on digital transformation 
 

Correct Answer: b) Waste prevention and product life cycle extension 
Explanation: The circular economy promotes resource efficiency and sustainability. 

 

16. What is an essential role of technology in sustainability governance? 
a) Automating compliance tracking and environmental reporting 
b) Eliminating the need for regulations 
c) Replacing human decision-making with AI 
d) Discouraging sustainable innovation 
 

Correct Answer: a) Automating compliance tracking and environmental reporting 
Explanation: Technology enhances monitoring and enforcement of sustainability policies. 

 

17. Which of the following is a critical aspect of participatory governance in sustainability? 
a) Exclusive decision-making by government entities 
b) Engaging multiple stakeholders, including businesses and communities 
c) Prioritizing economic interests over environmental concerns 
d) Allowing industries to regulate their sustainability efforts without oversight 
 

Correct Answer: b) Engaging multiple stakeholders, including businesses and communities 
Explanation: Participatory governance includes collaboration among governments, businesses, and civil society to create effective sustainability policies. 

 

18. Which of the following best represents an example of a market-based sustainability policy instrument? 
a) Public awareness campaigns on climate change 
b) Cap-and-trade emissions trading systems 
c) Government-funded tree-planting programs 
d) A voluntary recycling program with no penalties 
 

Correct Answer: b) Cap-and-trade emissions trading systems 
Explanation: Market-based instruments, like cap-and-trade, create financial incentives for reducing carbon emissions. 

 

19. Which of the following is a major challenge in implementing the circular economy at a national level? 
a) Lack of consumer demand for sustainable products 
b) High costs of transition and limited infrastructure for waste recycling 
c) Overregulation of industries preventing sustainability initiatives 
d) Lack of technological innovation 
 

Correct Answer: b) High costs of transition and limited infrastructure for waste recycling 
Explanation: Transitioning to a circular economy requires significant investment in recycling and resource efficiency. 

 

20. Why is life cycle assessment (LCA) an essential tool for sustainability governance? 
a) It determines the financial profitability of sustainability projects 
b) It assesses the environmental impact of a product or service throughout its life cycle 
c) It focuses solely on short-term energy efficiency improvements 
d) It eliminates the need for regulatory oversight 
 

Correct Answer: b) It assesses the environmental impact of a product or service throughout its life cycle 
Explanation: LCA helps measure sustainability performance from raw material extraction to disposal. 

 

21. What is a key advantage of using blockchain technology in sustainability governance? 
a) It eliminates all regulatory requirements 
b) It enhances transparency and traceability in sustainable supply chains 
c) It reduces the need for renewable energy investment 
d) It prevents organizations from reporting sustainability metrics 
 

Correct Answer: b) It enhances transparency and traceability in sustainable supply chains 
Explanation: Blockchain ensures secure and verifiable sustainability data for corporate accountability. 

 

22. Which of the following is a key challenge in implementing sustainability governance in developing countries? 
a) A surplus of sustainability funding 
b) Political instability and lack of regulatory enforcement 
c) Overinvestment in renewable energy infrastructure 
d) Lack of global cooperation on sustainability goals 
 

Correct Answer: b) Political instability and lack of regulatory enforcement 
Explanation: Weak governance structures and limited resources hinder sustainability efforts in developing nations. 

 

23. Which of the following best describes the concept of environmental justice? 
a) Prioritizing the environment over economic and social factors 
b) Ensuring fair distribution of environmental benefits and burdens across all communities 
c) Restricting access to environmental resources to prevent overuse 
d) Focusing only on urban environmental concerns 
 

Correct Answer: b) Ensuring fair distribution of environmental benefits and burdens across all communities 
Explanation: Environmental justice promotes equitable treatment in environmental policymaking. 

 

24. Which approach is most effective for balancing sustainability with economic development? 
a) Prioritizing financial growth over environmental protection 
b) Implementing policies that integrate sustainability with economic incentives 
c) Removing all regulations to increase industrial output 
d) Delaying sustainability initiatives until economic stability is achieved 


Correct Answer: b) Implementing policies that integrate sustainability with economic incentives 
Explanation: Sustainable economic policies ensure long-term environmental and social benefits while supporting growth. 


25. Which of the following is a core principle of sustainability governance? 

a) Centralized control 

b) Exclusive decision-making 

c) Transparency and Accountability 

d) Independent operation  

Correct Answer: c) Transparency and Accountability 
Explanation: Sustainability governance emphasizes open decision-making processes where stakeholders can hold decision-makers responsible. 



26. What is the role of stakeholders in sustainability governance? 

a) To create resource constraints. 

b) To operate independently of governance structures. 

c) To advocate for exclusive interests. 

d) To bring diverse perspectives, resources, and expertise.  


Correct Answer: d) To bring diverse perspectives, resources, and expertise. 

Explanation: Stakeholders provide different viewpoints, resources, and knowledge, which are crucial for effective sustainability governance. 

27. Which ethical theory emphasizes maximizing overall well-being and can guide policies for optimal resource allocation? 

a) Utilitarianism 

b) Deontology 

c) Virtue ethics 

d) Ethical egoism  


Correct Answer: a) Utilitarianism 

Explanation: Utilitarianism focuses on maximizing overall well-being, making it suitable for policies aimed at optimal resource allocation for the greatest societal benefit. 


28. The Brundtland Report of 1987 was significant because it:
a) Focused on reactive governance.
b) Introduced the concept of sustainable development and the need for proactive governance.
c) Established frameworks like Agenda-21
d) Primarily addressed environmental degradation.
Correct Answer: b) Introduced the concept of sustainable development and the need for proactive governance.
Explanation: The Brundtland Report highlighted the importance of addressing environmental and social issues proactively by introducing sustainable development.



"""
def parse_questions(text):
    """Parses questions from a formatted text and extracts question details."""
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

        # Identify and separate options, correct answer, and explanation
        for line in lines[1:]:
            line = line.strip()
            if re.match(r'^[a-d]\)', line):
                options.append(line.strip())  # Append option
            elif line.startswith('Correct Answer:'):
                correct_answer = line.replace('Correct Answer:', '').strip()
            elif line.startswith('Explanation:'):
                explanation = line.replace('Explanation:', '').strip()

        # Ensure correct_answer is not None
        if correct_answer is None:
            print(f"Warning: No correct answer found for question: {question_text}")
            continue

        # Remove the option letter from correct_answer
        correct_answer_option = re.sub(r'^[a-d]\)\s*', '', correct_answer)

        # Check if correct_answer exists in options
        options_cleaned = [re.sub(r'^[a-d]\)\s*', '', opt) for opt in options]

        # print("\n-----------------------------------------")
        # print(f"Checking question: {question_text}")
        # print(f"Options: {options_cleaned}")
        # print(f"Correct Answer Extracted: {correct_answer_option}")
        # print("-----------------------------------------\n")
        if correct_answer_option not in options_cleaned:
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
    """Creates a QTI XML file from parsed questions."""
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
        except ValueError:
            print(f"Error: Correct answer '{q['answer']}' not found in options for question: {q['question']}")
            continue

        setvar = etree.SubElement(correct_resp, "setvar", action="Set")
        setvar.text = "1"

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
qti_file = 'MS-600.qti'  # Output QTI file path

create_qti(questions, qti_file)