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


Question 3: What is a key challenge in achieving energy sustainability?

· A) Limited availability of non-renewable resources

· B) Dependence on fossil fuels

· C) High cost of renewable energy technology

· D) All of the above

Answer: D) All of the above 
Explanation: The challenges in energy sustainability include limited non-renewable resources, dependence on fossil fuels, and the high cost of transitioning to renewable energy sources.


Question 4: The United Nations Sustainable Development Goal (SDG) related to clean water and sanitation is:

· A) SDG 4

· B) SDG 6

· C) SDG 10

· D) SDG 12

Answer: B) SDG 6 
Explanation: SDG 6 aims to ensure availability and sustainable management of water and sanitation for all.

Question 5: What is the role of corporate social responsibility (CSR) in sustainability?

· A) It involves focusing solely on increasing company profits

· B) It encourages companies to take responsibility for their environmental and social impacts

· C) It focuses exclusively on legal compliance

· D) It is only concerned with financial sustainability

Answer: B) It encourages companies to take responsibility for their environmental and social impacts 
Explanation: CSR is a business approach that promotes accountability for environmental and social impacts, aiming to contribute positively to society.


Question 6: Which of the following renewable energy sources is most commonly used for large-scale power generation?

· A) Wind energy

· B) Solar energy

· C) Geothermal energy

· D) Hydropower

Answer: D) Hydropower 
Explanation: Hydropower is one of the most widely used renewable energy sources for large-scale electricity generation globally.


Question 7: What is the primary objective of regional sustainability initiatives?

· A) Promoting industrial growth without considering environmental impacts

· B) Planning and developing smart cities that integrate technology and sustainability

· C) Focusing only on cultural sustainability

· D) Reducing corporate taxes to encourage urban development

Answer: B) Planning and developing smart cities that integrate technology and sustainability 
Explanation: Regional sustainability initiatives focus on developing urban areas that incorporate smart technology and sustainable practices to ensure long-term environmental and social well-being.


Question 8: In the water-energy-food nexus, what does the term "nexus" refer to?

· A) The separation of the water, energy, and food sectors

· B) The interconnectedness between water, energy, and food systems

· C) A system of managing only food resources

· D) The use of fossil fuels for both energy and food production

Answer: B) The interconnectedness between water, energy, and food systems 
Explanation: The water-energy-food nexus refers to the interdependent relationships between these three critical resources and their management.


Question 9: Which of the following is a key challenge in achieving urban sustainability?

· A) Overpopulation in rural areas

· B) Lack of technology in cities

· C) Balancing urban growth with environmental sustainability

· D) Limited access to clean drinking water

Answer: C) Balancing urban growth with environmental sustainability 
Explanation: Urban sustainability aims to manage the growth of cities while ensuring that natural resources are used efficiently, and ecosystems are preserved.

Question 10: How does cultural sustainability contribute to the broader goals of sustainability?

· A) By focusing exclusively on economic development

· B) By preserving cultural diversity, heritage, and traditions

· C) By ignoring social and environmental sustainability

· D) By promoting rapid industrialization in developing countries

Answer: B) By preserving cultural diversity, heritage, and traditions 
Explanation: Cultural sustainability involves safeguarding cultural diversity and heritage, which is integral to creating equitable and resilient societies.


Question 11: Which of the following best describes the concept of cultural sustainability?

· A) Promoting economic growth while ignoring cultural traditions

· B) Preserving cultural heritage and diversity to foster sustainable development

· C) Focusing exclusively on the protection of natural resources

· D) Prioritizing financial sustainability over cultural aspects

Answer: B) Preserving cultural heritage and diversity to foster sustainable development 
Explanation: Cultural sustainability focuses on maintaining and promoting cultural diversity and heritage as a key component of overall sustainability.


Question 12: Which of the following is NOT one of the four interconnected dimensions of sustainability?

· A) Environmental sustainability

· B) Technological sustainability

· C) Economic sustainability

· D) Social sustainability

Answer: B) Technological sustainability 
Explanation: The four dimensions of sustainability are environmental, social, economic, and cultural. Technological sustainability is not one of the core dimensions.


Question 13: What is the goal of corporate social responsibility (CSR) in sustainability?

· A) To increase profits by any means

· B) To integrate social and environmental concerns into business operations

· C) To focus solely on environmental protection

· D) To promote short-term financial success

Answer: B) To integrate social and environmental concerns into business operations 
Explanation: CSR involves taking responsibility for a company’s impact on society and the environment by incorporating sustainability into their practices.


Question 14: Which SDG focuses on clean and affordable energy?

· A) SDG 4

· B) SDG 7

· C) SDG 12

· D) SDG 14

Answer: B) SDG 7 
Explanation: SDG 7 aims to ensure access to affordable, reliable, sustainable, and modern energy for all.

Question 15: What is a major challenge for achieving food security in developing countries?

· A) Overproduction of food

· B) Poor distribution networks and inadequate infrastructure

· C) Over-dependence on local agricultural systems

· D) Focus on international markets over local markets

Answer: B) Poor distribution networks and inadequate infrastructure 
Explanation: Lack of proper infrastructure and inefficient distribution networks hinder access to sufficient and nutritious food in many developing regions.

Question 16: What is one key factor driving the need for sustainable water management?

· A) Increased rainfall due to climate change

· B) Urbanization leading to higher demand for water

· C) Decrease in global population

· D) Abundance of clean water

Answer: B) Urbanization leading to higher demand for water 
Explanation: Rapid urbanization places greater stress on water resources, making sustainable water management critical for long-term availability.

Question 17: Which renewable energy source is most appropriate for regions with strong coastal winds?

· A) Geothermal energy

· B) Wind energy

· C) Hydropower

· D) Biomass energy

Answer: B) Wind energy 
Explanation: Wind energy is particularly effective in coastal regions where strong winds are prevalent, making it a viable option for generating renewable electricity.


Question 18: Which strategy is least likely to contribute to corporate sustainability?

· A) Implementing renewable energy solutions within corporate facilities

· B) Focusing solely on short-term profits

· C) Adopting sustainable supply chain practices

· D) Engaging employees in sustainability initiatives

Answer: B) Focusing solely on short-term profits 
Explanation: Sustainability focuses on long-term viability, while focusing only on short-term profits may harm sustainable practices.

Question 19: Which concept best reflects the “food-energy-water nexus”?

· A) The interdependence between agriculture, renewable energy, and transportation

· B) The close relationship between water management, energy production, and food security

· C) The competition between water and energy resources

· D) The substitution of food production for energy generation

Answer: B) The close relationship between water management, energy production, and food security 
Explanation: The food-energy-water nexus highlights the interdependent relationships between these three critical resources.

Question 20: Which of the following can best help ensure long-term energy sustainability?

· A) Continuing the use of fossil fuels with minor efficiency improvements

· B) Investing in renewable energy sources and energy efficiency technologies

· C) Focusing on nuclear energy only

· D) Limiting energy production to coal and oil

Answer: B) Investing in renewable energy sources and energy efficiency technologies 
Explanation: Renewable energy and energy efficiency are key to achieving long-term energy sustainability and reducing reliance on fossil fuels.

Question 21: How do smart cities contribute to regional sustainability?

· A) By prioritizing industrialization over environmental protection

· B) By incorporating technology and sustainable practices in urban planning

· C) By focusing on rapid development without considering environmental impacts

· D) By increasing the use of non-renewable energy sources

Answer: B) By incorporating technology and sustainable practices in urban planning 
Explanation: Smart cities aim to improve sustainability by leveraging technology and innovative practices to reduce resource consumption and enhance quality of life.

Question 22: Which of the following is a potential benefit of sustainable agricultural practices?

· A) Over-exploitation of soil and natural resources

· B) Reduced biodiversity in ecosystems

· C) Preservation of soil health and water resources

· D) Increased reliance on synthetic fertilizers

Answer: C) Preservation of soil health and water resources 
Explanation: Sustainable agriculture focuses on preserving the environment, maintaining biodiversity, and ensuring the long-term viability of farming systems.

Question 23: What is one major goal of corporate sustainability reporting?

· A) To mislead stakeholders about a company’s environmental performance

· B) To provide transparent information about a company’s sustainability efforts

· C) To ensure short-term gains in stock price

· D) To focus only on the financial performance of a company

Answer: B) To provide transparent information about a company’s sustainability efforts 
Explanation: Corporate sustainability reporting aims to inform stakeholders about a company’s environmental, social, and governance practices in a transparent and accountable manner.

Question 24: Which of the following is a challenge to the implementation of renewable energy technologies?

· A) Abundant renewable resources worldwide

· B) High initial capital costs for renewable energy infrastructure

· C) Lack of political support for fossil fuels

· D) Excessive energy efficiency in renewable systems

Answer: B) High initial capital costs for renewable energy infrastructure 
Explanation: Despite long-term savings, renewable energy technologies often require high upfront investments, which can be a barrier to widespread adoption.

Question 25: What is the purpose of smart city initiatives in sustainability?

· A) To build cities without regard for environmental impacts

· B) To integrate technology to enhance urban efficiency and reduce resource consumption

· C) To develop cities based only on economic growth

· D) To limit population growth in urban areas

Answer: B) To integrate technology to enhance urban efficiency and reduce resource consumption 
Explanation: Smart city initiatives aim to improve the efficiency of urban systems by integrating technology and sustainable practices to reduce environmental impacts.

Question 26: Which of the following is a key factor in achieving social sustainability?

· A) Promoting equitable access to resources and opportunities

· B) Focusing solely on economic growth

· C) Ignoring cultural differences in policy decisions

· D) Limiting participation in decision-making to governmental officials

Answer: A) Promoting equitable access to resources and opportunities 
Explanation: Social sustainability focuses on creating just and equitable societies by ensuring equal access to resources and opportunities for all individuals.

Question 27: What role does public health play in the context of food security and nutrition sustainability?

· A) It focuses only on food distribution systems

· B) It ensures equitable access to healthy and nutritious food for all populations

· C) It promotes the use of pesticides in agriculture

· D) It encourages fast food consumption as a primary food source

Answer: B) It ensures equitable access to healthy and nutritious food for all populations 
Explanation: Public health initiatives focus on improving access to nutritious food and promoting healthy dietary practices to ensure food security and well-being.

Question 28: How does energy sustainability impact global economic growth?

· A) It slows down economic growth due to the high cost of renewable energy.

· B) It promotes long-term economic growth by reducing reliance on fossil fuels and improving energy efficiency.

· C) It has no impact on economic growth.

· D) It accelerates short-term economic growth but harms environmental goals.

Answer: B) It promotes long-term economic growth by reducing reliance on fossil fuels and improving energy efficiency. 
Explanation: Energy sustainability supports long-term economic growth by promoting the use of renewable energy sources and reducing environmental damage caused by fossil fuels.

Question 29: Which of the following factors is critical to ensuring water resource sustainability in urban areas?

· A) Expanding water infrastructure without addressing waste

· B) Implementing water-saving technologies and improving water governance

· C) Relying solely on surface water for all water needs

· D) Decreasing water prices for consumers

Answer: B) Implementing water-saving technologies and improving water governance 
Explanation: Sustainable water resource management requires the adoption of efficient water-saving technologies and improved governance to reduce waste and ensure long-term availability.

Question 30: Which pillar of food security focuses on the physical and economic ability of individuals to acquire food?

· A) Stability

· B) Utilization

· C) Availability

· D) Access

Answer: D) Access 
Explanation: Access is one of the four pillars of food security, ensuring that individuals can physically and economically obtain the food they need for a healthy life.


Question 31: What is the primary goal of implementing sustainability in corporate operations?

· A) Maximizing short-term profits

· B) Achieving long-term financial success while minimizing environmental and social harm

· C) Reducing costs by cutting corners in environmental regulations

· D) Promoting competitive business practices without regard for sustainability

Answer: B) Achieving long-term financial success while minimizing environmental and social harm
Explanation: Corporate sustainability seeks to create long-term value by balancing financial performance with positive environmental and social outcomes.

Question 32: Which SDG focuses on ensuring sustainable consumption and production patterns?

· A) SDG 12

· B) SDG 13

· C) SDG 9

· D) SDG 6

Answer: A) SDG 12 
Explanation: SDG 12 aims to ensure sustainable consumption and production, addressing issues such as resource efficiency, waste reduction, and sustainable business practices.

Question 33: What is a key factor in achieving urban sustainability?

· A) Increasing energy consumption through inefficient technologies

· B) Developing infrastructure for renewable energy and sustainable transportation

· C) Prioritizing population growth without planning for resource management

· D) Ignoring the impact of climate change on urban planning

Answer: B) Developing infrastructure for renewable energy and sustainable transportation 
Explanation: Urban sustainability requires the development of infrastructure that supports renewable energy and efficient transportation to minimize environmental impact and enhance quality of life.

Question 34: Which of the following best describes the concept of environmental sustainability?

· A) Prioritizing economic development over environmental conservation

· B) Meeting current environmental needs without compromising the ability of future generations to meet theirs

· C) Ignoring biodiversity in favor of agricultural development

· D) Focusing only on reducing waste

Answer: B) Meeting current environmental needs without compromising the ability of future generations to meet theirs 
Explanation: Environmental sustainability ensures that natural resources and ecosystems are preserved for the long term, allowing future generations to thriv

Question 35: Which term describes the use of technological solutions to improve the efficiency and sustainability of urban infrastructure?

· A) Industrialization

· B) Smart cities

· C) Traditional urbanization

· D) Rural development

Answer: B) Smart cities 
Explanation: Smart cities use technology to improve infrastructure efficiency, reduce resource consumption, and create sustainable living environments.

Question 36: Which of the following strategies is most likely to support long-term food security?

· A) Dependence on imported food supplies

· B) Sustainable agricultural practices that enhance soil health

· C) Relying solely on monoculture farming

· D) Overproduction to meet short-term demands

Answer: B) Sustainable agricultural practices that enhance soil health 
Explanation: Sustainable agricultural practices that prioritize soil health, water management, and biodiversity support long-term food security.

Question 37: Which of the following best describes the role of cultural sustainability?

· A) Promoting rapid industrialization

· B) Preserving and promoting cultural diversity, values, and traditions

· C) Prioritizing economic growth over cultural heritage

· D) Limiting community engagement in cultural preservation

Answer: B) Preserving and promoting cultural diversity, values, and traditions 
Explanation: Cultural sustainability focuses on maintaining and promoting cultural diversity, values, and traditions, which are essential to the overall sustainability framework.

Question 38: In the context of corporate sustainability, which practice is considered most effective for addressing climate change?

· A) Expanding fossil fuel extraction

· B) Implementing carbon-neutral energy solutions

· C) Ignoring environmental regulations

· D) Increasing emissions to support economic growth

Answer: B) Implementing carbon-neutral energy solutions 
Explanation: Carbon-neutral energy solutions are a critical part of corporate sustainability efforts to address climate change and reduce greenhouse gas emissions.

Question 39: What role does biodiversity play in achieving sustainability?

· A) It has no role in sustainability.

· B) It supports ecosystem health and resilience, which are critical for long-term sustainability.

· C) It only affects cultural sustainability, not environmental sustainability.

· D) It primarily benefits agricultural sustainability alone.

Answer: B) It supports ecosystem health and resilience, which are critical for long-term sustainability. 
Explanation: Biodiversity contributes to ecosystem stability, resilience, and the provision of essential ecosystem services, making it vital for sustainability.

Question 40: What is the primary goal of sustainable energy systems?

· A) To use as much fossil fuel as possible

· B) To ensure energy security and minimize environmental impact through the use of renewable sources

· C) To prioritize short-term profits over energy efficiency

· D) To delay the adoption of renewable energy technologies

Answer: B) To ensure energy security and minimize environmental impact through the use of renewable sources 
Explanation: Sustainable energy systems aim to reduce reliance on fossil fuels, promote energy efficiency, and minimize environmental damage by utilizing renewable energy sources.

Question 41: How can businesses contribute to achieving the UN Sustainable Development Goals (SDGs)?

· A) By ignoring sustainability practices

· B) By integrating sustainability into their core operations and reporting on their progress

· C) By prioritizing profit maximization only

· D) By outsourcing sustainability efforts to third parties

Answer: B) By integrating sustainability into their core operations and reporting on their progress 
Explanation: Businesses play a key role in achieving the SDGs by adopting sustainable practices, reporting on their progress, and contributing to environmental and social well-being.

Question 42: Which of the following best describes the concept of “triple bottom line” reporting?

· A) Financial profits, social equity, and environmental protection

· B) Industrial profits, technology advancements, and social media engagement

· C) Profit, government regulation, and resource use

· D) Economic growth, resource extraction, and pollution control

Answer: A) Financial profits, social equity, and environmental protection 
Explanation: The "triple bottom line" refers to measuring a company’s success based on financial performance, social equity, and environmental impact.

Question 43: Which of the following sectors has the greatest potential for reducing greenhouse gas emissions through sustainable practices?

· A) The tourism industry

· B) The energy sector

· C) The entertainment industry

· D) The fashion industry

Answer: B) The energy sector 
Explanation: The energy sector is one of the largest contributors to greenhouse gas emissions, and shifting to renewable energy sources can significantly reduce these emissions.

Question 44: What is the key challenge of implementing sustainability in agricultural systems?

· A) Overuse of renewable resources

· B) Ensuring food production while protecting natural resources and ecosystems

· C) Focusing solely on maximizing production without considering sustainability

· D) Ignoring biodiversity in favor of high-yield farming

Answer: B) Ensuring food production while protecting natural resources and ecosystems 
Explanation: Sustainable agriculture aims to balance food production with environmental protection, ensuring long-term viability and health of ecosystems.

Question 45: How do smart regions promote sustainability at the regional level?

· A) By reducing the focus on technology and infrastructure

· B) By integrating sustainable practices in transportation, energy use, and infrastructure development

· C) By prioritizing industrial growth without considering resource use

· D) By limiting regional cooperation in sustainability initiatives

Answer: B) By integrating sustainable practices in transportation, energy use, and infrastructure development 
Explanation: Smart regions promote sustainability by implementing green technologies and systems in regional planning and infrastructure, thereby improving energy efficiency and reducing the environmental footprint.

Question 46: Which of the following practices contributes to economic sustainability in global development?

· A) Exploiting non-renewable resources for short-term profit

· B) Investing in green technologies and fair trade practices

· C) Prioritizing rapid industrialization without environmental considerations

· D) Ignoring the needs of future generations

Answer: B) Investing in green technologies and fair trade practices 
Explanation: Economic sustainability involves long-term strategies like investing in green technologies and fair trade, which balance profitability with environmental and social responsibility.

Question 47: What is the primary role of Corporate Social Responsibility (CSR) in sustainability?

· A) Focusing solely on profit maximization for shareholders

· B) Ensuring that businesses contribute positively to social, environmental, and economic well-being

· C) Reducing corporate transparency and accountability

· D) Limiting environmental investments to regulatory requirements

Answer: B) Ensuring that businesses contribute positively to social, environmental, and economic well-being 
Explanation: CSR focuses on making businesses accountable for their impact on society and the environment, ensuring they act in the best interests of all stakeholders, not just shareholders.

Question 48: Which of the following renewable energy technologies has the highest capacity for providing base-load power, making it highly reliable?

· A) Solar energy

· B) Wind energy

· C) Geothermal energy

· D) Biomass energy

Answer: C) Geothermal energy 
Explanation: Geothermal energy can provide consistent base-load power, unlike intermittent sources like solar and wind, making it a highly reliable renewable energy option.

Question 49: Which global event is primarily focused on climate change and sustainability?

· A) The World Economic Forum

· B) The UN Climate Change Conference (COP)

· C) The Olympic Games

· D) The G20 Summit

Answer: B) The UN Climate Change Conference (COP) 
Explanation: The UN Climate Change Conference (COP) is the leading global event where countries come together to negotiate and discuss climate action and sustainability efforts.

Question 50: Which of the following is a key benefit of transitioning to renewable energy sources?

· A) Increased greenhouse gas emissions

· B) Reduced air and water pollution

· C) Higher dependence on fossil fuels

· D) Lower energy efficiency

Answer: B) Reduced air and water pollution 
Explanation: Transitioning to renewable energy sources reduces air and water pollution, as renewables do not emit harmful pollutants like fossil fuel-based energy generation.

Question 51: What is the significance of cultural diversity in sustainability?

· A) It hinders sustainable development by creating unnecessary complexity

· B) It strengthens community resilience and promotes diverse approaches to sustainable living

· C) It focuses only on maintaining traditional practices that do not support modernization

· D) It is unrelated to sustainability efforts

Answer: B) It strengthens community resilience and promotes diverse approaches to sustainable living 
Explanation: Cultural diversity is important in sustainability as it fosters different perspectives, practices, and solutions that strengthen resilience and adaptability in communities.

Question 52: Which SDG directly addresses the need for responsible consumption and production?

· A) SDG 6

· B) SDG 10

· C) SDG 12

· D) SDG 14

Answer: C) SDG 12 
Explanation: SDG 12 focuses on ensuring sustainable consumption and production patterns, emphasizing the importance of resource efficiency and waste reduction.

Question 53: Which of the following best describes the "water-energy-food nexus"?

· A) The interrelationship between water, energy, and food systems that requires integrated management

· B) A model for increasing industrial production without affecting water and food systems

· C) A strategy for improving food security by focusing solely on water management

· D) An energy policy that prioritizes water-intensive energy sources

Answer: A) The interrelationship between water, energy, and food systems that requires integrated management 
Explanation: The water-energy-food nexus refers to the interdependencies between these three systems and the need for integrated management to ensure sustainability.

Question 54: What is one of the main challenges in achieving global food security?

· A) Over-reliance on traditional farming methods

· B) Climate change affecting crop yields and food distribution

· C) Excessive availability of arable land

· D) Rapid adoption of genetically modified crops

Answer: B) Climate change affecting crop yields and food distribution 
Explanation: Climate change has a direct impact on food security by reducing crop yields, disrupting distribution systems, and exacerbating food shortages in vulnerable regions.

Question 55: Which concept promotes balancing economic growth with environmental protection and social equity?

· A) Corporate Social Responsibility

· B) Sustainable Development

· C) Industrialization

· D) Market-driven Economics

Answer: B) Sustainable Development 
Explanation: Sustainable development aims to balance economic growth with environmental protection and social equity to ensure the well-being of future generations.

Question 56: Which of the following is a key goal of urban sustainability?

· A) Rapid industrialization without considering resource depletion

· B) Integrating green spaces and sustainable infrastructure in city planning

· C) Expanding urban sprawl into rural areas without regulation

· D) Ignoring climate change impacts on urban environments

Answer: B) Integrating green spaces and sustainable infrastructure in city planning 
Explanation: Urban sustainability focuses on incorporating green spaces, efficient resource use, and sustainable infrastructure to create resilient, livable cities.


"""

def parse_questions(text):
    # Split questions based on "Question" keyword
    question_blocks = re.split(r'Question \d+:', text.strip())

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

        # Extract the options and answers
        for line in lines[1:]:
            line = line.strip()
            if re.match(r'·\s[A-D]\)', line):  # Matches the pattern for options
                options.append(line[2:].strip())  # Remove the bullet point and whitespace
            elif line.startswith('Answer:'):
                correct_answer = line.replace('Answer:', '').strip()
            elif line.startswith('Explanation:'):
                explanation = line.replace('Explanation:', '').strip()

        # Ensure correct answer exists in options
        correct_answer_text = correct_answer.split(')')[1].strip() if correct_answer else None
        if correct_answer_text not in [o.split(')')[1].strip() for o in options]:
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
            correct_option_id = [o.split(')')[1].strip() for o in q['options']].index(q['answer'].split(')')[1].strip()) + 1
            varequal.text = f"option{correct_option_id}"
        except ValueError as e:
            print(f"Error: Correct answer '{q['answer']}' not found in options for question: {q['question']}")
            continue

        setvar = etree.SubElement(correct_resp, "setvar", action="Set")
        setvar.text = "100"  # Assuming correct answers get 100 points

        displayfeedback = etree.SubElement(correct_resp, "displayfeedback", feedbacktype="Response", linkrefid="correct_fb")

        incorrect_resp = etree.SubElement(resprocessing, "respcondition", title="incorrect")
        conditionvar_incorrect = etree.SubElement(incorrect_resp, "conditionvar")
        other = etree.SubElement(conditionvar_incorrect, "other")

        setvar_incorrect = etree.SubElement(incorrect_resp, "setvar", action="Set")
        setvar_incorrect.text = "0"  # Incorrect answers get 0 points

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
