from lxml import etree
import re

# Define your questions as a string
questions_text = """

1.	What is the primary goal of Agile project management?
o	A) To increase project costs
o	B) To deliver value to the customer through iterative and incremental development
o	C) To extend project timelines
o	D) To reduce project quality
o	Correct Answer: B) To deliver value to the customer through iterative and incremental development
o	Explanation: Agile focuses on delivering value by developing products in small, manageable increments.
2.	Which of the following is a key principle of the Agile Manifesto?
o	A) Comprehensive documentation
o	B) Contract negotiation
o	C) Customer collaboration over contract negotiation
o	D) Following a strict plan
o	Correct Answer: C) Customer collaboration over contract negotiation
o	Explanation: Agile emphasizes customer collaboration over rigid contract terms.
3.	What is a sprint in Agile methodology?
o	A) A long-term project plan
o	B) A fixed-length iteration where a set amount of work is completed
o	C) A method for testing software
o	D) A document outlining project requirements
o	Correct Answer: B) A fixed-length iteration where a set amount of work is completed
o	Explanation: Sprints are time-boxed iterations in which specific work is completed and reviewed.
4.	Which Agile framework uses roles such as Product Owner, Scrum Master, and Development Team?
o	A) Kanban
o	B) XP (Extreme Programming)
o	C) Scrum
o	D) Lean
o	Correct Answer: C) Scrum
o	Explanation: Scrum is an Agile framework with specific roles including Product Owner, Scrum Master, and Development Team.
5.	What is the main focus of a daily stand-up meeting in Agile?
o	A) Discussing long-term project plans
o	B) Reviewing detailed project documentation
o	C) Providing a status update and identifying impediments
o	D) Negotiating project contracts
o	Correct Answer: C) Providing a status update and identifying impediments
o	Explanation: Daily stand-ups are short meetings focused on status updates and identifying any obstacles.
6.	In Agile, what is a product backlog?
o	A) A list of project risks
o	B) A prioritized list of work for the development team
o	C) A detailed project plan
o	D) A collection of project reports
o	Correct Answer: B) A prioritized list of work for the development team
o	Explanation: The product backlog is a prioritized list of tasks and requirements for the development team.
7.	What is the role of the Product Owner in Scrum?
o	A) To manage the development team
o	B) To facilitate Scrum meetings
o	C) To represent the stakeholders and prioritize the backlog
o	D) To write code
o	Correct Answer: C) To represent the stakeholders and prioritize the backlog
o	Explanation: The Product Owner represents stakeholders and prioritizes the product backlog based on business value.
8.	Which Agile practice focuses on continuous integration and delivery?
o	A) Scrum
o	B) Kanban
o	C) XP (Extreme Programming)
o	D) Lean
o	Correct Answer: C) XP (Extreme Programming)
o	Explanation: XP emphasizes continuous integration and delivery, with frequent releases and customer feedback.
9.	What is a key benefit of using Agile methodologies?
o	A) Increased project costs
o	B) Rigid adherence to initial project plans
o	C) Flexibility to adapt to changing requirements
o	D) Extended project timelines
o	Correct Answer: C) Flexibility to adapt to changing requirements
o	Explanation: Agile methodologies provide the flexibility to respond to changes in requirements throughout the project lifecycle.
10.	What does the term "user story" refer to in Agile?
o	A) A detailed project report
o	B) A high-level description of a feature from an end-user perspective
o	C) A method for testing software
o	D) A project risk assessment
o	Correct Answer: B) A high-level description of a feature from an end-user perspective
o	Explanation: User stories are short, simple descriptions of a feature or functionality told from the perspective of the user.
11.	In Agile, what is a retrospective meeting?
o	A) A meeting to plan the next project phase
o	B) A review of the project documentation
o	C) A meeting to reflect on the past iteration and identify improvements
o	D) A status update meeting
o	Correct Answer: C) A meeting to reflect on the past iteration and identify improvements
o	Explanation: Retrospectives are held at the end of each iteration to reflect on what went well and what can be improved.
12.	What is the purpose of a burndown chart in Agile?
o	A) To track project costs
o	B) To visualize progress and remaining work in a sprint
o	C) To document project requirements
o	D) To assign tasks to team members
o	Correct Answer: B) To visualize progress and remaining work in a sprint
o	Explanation: Burndown charts show the amount of work completed and remaining in a sprint, helping teams track their progress.
13.	Which Agile framework uses a visual board to manage work in progress?
o	A) Scrum
o	B) XP (Extreme Programming)
o	C) Kanban
o	D) Lean
o	Correct Answer: C) Kanban
o	Explanation: Kanban uses a visual board to represent the flow of work and manage work in progress.
14.	What is the definition of "done" in Agile?
o	A) When all project tasks are assigned
o	B) When the code is written
o	C) When the product meets the agreed-upon acceptance criteria
o	D) When the project plan is finalized
o	Correct Answer: C) When the product meets the agreed-upon acceptance criteria
o	Explanation: The definition of "done" ensures that all acceptance criteria are met and the product is ready for delivery.
15.	In Agile, what does WIP stand for?
o	A) Work in Process
o	B) Work in Planning
o	C) Work in Progress
o	D) Work in Performance
o	Correct Answer: C) Work in Progress
o	Explanation: WIP stands for Work in Progress, representing the tasks that are currently being worked on.
16.	What is the primary focus of Lean methodology in Agile?
o	A) Increasing project scope
o	B) Reducing waste and improving efficiency
o	C) Extending project timelines
o	D) Increasing project costs
o	Correct Answer: B) Reducing waste and improving efficiency
o	Explanation: Lean methodology aims to reduce waste and enhance efficiency in project processes.
17.	Which of the following best describes Agile estimation techniques?
o	A) Using precise, detailed estimates
o	B) Using relative sizing and effort estimation
o	C) Ignoring estimates
o	D) Estimating only at the beginning of the project
o	Correct Answer: B) Using relative sizing and effort estimation
o	Explanation: Agile estimation techniques often involve relative sizing and estimating effort rather than precise, detailed estimates.
18.	What is the purpose of a release planning meeting in Agile?
o	A) To finalize the project budget
o	B) To plan the work for a series of sprints and define the release goals
o	C) To review project risks
o	D) To assign tasks to team members
o	Correct Answer: B) To plan the work for a series of sprints and define the release goals
o	Explanation: Release planning meetings help teams plan and set goals for upcoming releases over several sprints.
19.	What is meant by "incremental development" in Agile?
o	A) Delivering the entire product at once
o	B) Building and delivering the product in small, manageable increments
o	C) Ignoring user feedback
o	D) Completing project documentation first
o	Correct Answer: B) Building and delivering the product in small, manageable increments
o	Explanation: Incremental development involves delivering the product in small parts, allowing for frequent feedback and adjustments.
20.	Which role in Scrum is responsible for removing impediments?
o	A) Product Owner
o	B) Development Team
o	C) Scrum Master
o	D) Project Manager
o	Correct Answer: C) Scrum Master
o	Explanation: The Scrum Master is responsible for facilitating the Scrum process and removing any impediments that the team may encounter.
21.	In Agile, what does the term "iteration" refer to?
o	A) A detailed project plan
o	B) A single cycle of development work, typically lasting 1-4 weeks
o	C) A project risk assessment
o	D) A method for testing software
o	Correct Answer: B) A single cycle of development work, typically lasting 1-4 weeks
o	Explanation: An iteration (or sprint) is a time-boxed period during which specific work is completed and reviewed.
22.	What is the role of a Kanban board in Agile?
o	A) To create project reports
o	B) To visualize the workflow and manage work in progress
o	C) To document project risks
o	D) To assign tasks to team members
o	Correct Answer: B) To visualize the workflow and manage work in progress
o	Explanation: A Kanban board helps visualize the workflow, showing the progress of tasks and limiting work in progress.
23.	Which Agile principle emphasizes the importance of regular reflection and adaptation?
o	A) Customer collaboration
o	B) Responding to change over following a plan
o	C) Regular intervals for reflecting on how to become more effective
o	D) Contract negotiation
o	Correct Answer: C) Regular intervals for reflecting on how to become more effective
o	Explanation: Agile teams regularly reflect on their work to identify and implement improvements.
24.	What is the main purpose of the Agile Manifesto?
o	A) To define strict project management rules
o	B) To outline a flexible, value-driven approach to software development
o	C) To provide detailed project plans
o	D) To standardize project documentation
o	Correct Answer: B) To outline a flexible, value-driven approach to software development
o	Explanation: The Agile Manifesto emphasizes values and principles for delivering high-quality software.
25.	What does the term "cross-functional team" mean in Agile?
o	A) A team with members who have similar skills
o	B) A team with members who have diverse skills and expertise
o	C) A team that works on multiple projects simultaneously
o	D) A team that focuses only on testing
o	Correct Answer: B) A team with members who have diverse skills and expertise
o	Explanation: Cross-functional teams consist of members with various skills, allowing them to complete all aspects of the project.
26.	In Agile, what is a "time-boxed" activity?
o	A) An activity that has a fixed duration
o	B) An activity that is performed at the end of the project
o	C) An activity that is not time-sensitive
o	D) An activity that is continuously extended
o	Correct Answer: A) An activity that has a fixed duration
o	Explanation: Time-boxed activities have a predetermined duration and must be completed within that timeframe.
27.	Which of the following is a benefit of using Agile methodologies?
o	A) Inflexibility to changing requirements
o	B) Extended project timelines
o	C) Increased customer satisfaction through early and continuous delivery
o	D) Increased project costs
o	Correct Answer: C) Increased customer satisfaction through early and continuous delivery
o	Explanation: Agile methodologies focus on delivering value early and continuously, leading to higher customer satisfaction.
28.	What is a common practice for managing Agile projects?
o	A) Creating detailed project plans upfront
o	B) Adapting plans based on iterative feedback
o	C) Avoiding customer feedback
o	D) Ignoring changes in requirements
o	Correct Answer: B) Adapting plans based on iterative feedback
o	Explanation: Agile projects are managed by continuously adapting plans based on feedback from each iteration.
29.	What is the main focus of Extreme Programming (XP)?
o	A) Maximizing project costs
o	B) Delivering high-quality software through frequent releases and customer feedback
o	C) Extending project timelines
o	D) Reducing project quality
o	Correct Answer: B) Delivering high-quality software through frequent releases and customer feedback
o	Explanation: XP emphasizes frequent releases, continuous feedback, and high-quality software development.
30.	What is the primary role of the Scrum Master?
o	A) To represent stakeholders
o	B) To manage the development team
o	C) To facilitate the Scrum process and remove impediments
o	D) To write project documentation
o	Correct Answer: C) To facilitate the Scrum process and remove impediments
o	Explanation: The Scrum Master ensures the Scrum process runs smoothly and helps the team overcome obstacles.
31.	What is the Agile principle regarding responding to change?
o	A) Following a strict plan
o	B) Avoiding changes during the project
o	C) Responding to change over following a plan
o	D) Ignoring changes in requirements
o	Correct Answer: C) Responding to change over following a plan
o	Explanation: Agile values the ability to adapt to changes rather than rigidly sticking to a predefined plan.
32.	What is a feature of Kanban methodology?
o	A) Fixed-length iterations
o	B) Limiting work in progress
o	C) Detailed upfront planning
o	D) Emphasis on documentation
o	Correct Answer: B) Limiting work in progress
o	Explanation: Kanban limits work in progress to improve flow and ensure efficiency.
33.	In Agile, what is a story point?
o	A) A measure of task duration
o	B) A relative measure of the effort required to complete a user story
o	C) A method for tracking project costs
o	D) A detailed project report
o	Correct Answer: B) A relative measure of the effort required to complete a user story
o	Explanation: Story points are used to estimate the effort and complexity of completing user stories.
34.	What is the main advantage of continuous integration in Agile?
o	A) Increasing project costs
o	B) Allowing developers to integrate code frequently and detect issues early
o	C) Extending project timelines
o	D) Reducing customer feedback
o	Correct Answer: B) Allowing developers to integrate code frequently and detect issues early
o	Explanation: Continuous integration enables frequent code integration, helping to identify and fix issues promptly.
35.	What does the term "velocity" refer to in Agile?
o	A) The speed at which a team completes documentation
o	B) The number of story points a team completes in a sprint
o	C) The time taken to complete a project
o	D) The cost of the project
o	Correct Answer: B) The number of story points a team completes in a sprint
o	Explanation: Velocity measures the amount of work a team completes in a sprint, helping to predict future performance.
36.	What is the purpose of a sprint review in Scrum?
o	A) To assign tasks for the next sprint
o	B) To demonstrate completed work to stakeholders and gather feedback
o	C) To finalize project documentation
o	D) To conduct a risk assessment
o	Correct Answer: B) To demonstrate completed work to stakeholders and gather feedback
o	Explanation: Sprint reviews allow the team to showcase their work and gather feedback for future improvements.
37.	What is the benefit of pair programming in Agile?
o	A) Increasing project costs
o	B) Enhancing code quality through real-time collaboration
o	C) Extending project timelines
o	D) Reducing customer feedback
o	Correct Answer: B) Enhancing code quality through real-time collaboration
o	Explanation: Pair programming involves two developers working together on the same code, improving quality and knowledge sharing.
38.	Which Agile practice involves delivering working software frequently?
o	A) Sprint planning
o	B) Continuous integration
o	C) Incremental delivery
o	D) Retrospectives
o	Correct Answer: C) Incremental delivery
o	Explanation: Incremental delivery focuses on delivering small, workable pieces of software frequently to gather feedback and make improvements.
39.	What is a key characteristic of Agile teams?
o	A) Specialization in a single skill
o	B) Cross-functionality with diverse skills
o	C) Hierarchical structure
o	D) Large team size
o	Correct Answer: B) Cross-functionality with diverse skills
o	Explanation: Agile teams are typically cross-functional, meaning they have diverse skills to handle different aspects of the project.
40.	How does Agile handle project requirements?
o	A) By defining detailed requirements upfront
o	B) By adapting to changing requirements throughout the project
o	C) By avoiding requirements documentation
o	D) By fixing requirements at the start of the project
o	Correct Answer: B) By adapting to changing requirements throughout the project
o	Explanation: Agile methodologies embrace changing requirements, even late in development, to better meet customer needs.
41.	What is the focus of Lean software development?
o	A) Increasing project scope
o	B) Reducing waste and optimizing processes
o	C) Extending project timelines
o	D) Increasing project costs
o	Correct Answer: B) Reducing waste and optimizing processes
o	Explanation: Lean software development focuses on eliminating waste and improving efficiency in project processes.
42.	What is the main purpose of a sprint retrospective?
o	A) To review project risks
o	B) To reflect on the past sprint and identify areas for improvement
o	C) To assign tasks for the next sprint
o	D) To finalize project documentation
o	Correct Answer: B) To reflect on the past sprint and identify areas for improvement
o	Explanation: Sprint retrospectives are held at the end of each sprint to reflect on what went well and what can be improved.
43.	What does the term "empirical process control" mean in Agile?
o	A) Making decisions based on detailed plans
o	B) Making decisions based on observation, experience, and experimentation
o	C) Ignoring user feedback
o	D) Following strict procedures
o	Correct Answer: B) Making decisions based on observation, experience, and experimentation
o	Explanation: Empirical process control involves making decisions based on empirical evidence gathered through observation and experimentation.
44.	What is the purpose of a Kanban board?
o	A) To document project requirements
o	B) To visualize and manage work in progress
o	C) To conduct risk assessments
o	D) To assign tasks to team members
o	Correct Answer: B) To visualize and manage work in progress
o	Explanation: Kanban boards help teams visualize the flow of work and manage tasks effectively.
45.	Which Agile practice involves integrating code into a shared repository frequently?
o	A) Sprint planning
o	B) Continuous integration
o	C) Incremental delivery
o	D) Retrospectives
o	Correct Answer: B) Continuous integration
o	Explanation: Continuous integration involves frequently integrating code changes into a shared repository to detect issues early.
46.	What is the role of the Product Owner in Agile?
o	A) To manage the development team
o	B) To facilitate Scrum meetings
o	C) To represent the stakeholders and prioritize the backlog
o	D) To write code
o	Correct Answer: C) To represent the stakeholders and prioritize the backlog
o	Explanation: The Product Owner represents stakeholders and prioritizes the product backlog based on business value.
47.	What is the purpose of Agile estimation techniques?
o	A) To create detailed project plans
o	B) To estimate the relative effort and complexity of tasks
o	C) To avoid estimates
o	D) To extend project timelines
o	Correct Answer: B) To estimate the relative effort and complexity of tasks
o	Explanation: Agile estimation techniques, such as story points, help estimate the effort and complexity of tasks.
48.	What is the benefit of incremental delivery in Agile?
o	A) Increasing project costs
o	B) Delivering small, workable pieces of software frequently
o	C) Extending project timelines
o	D) Reducing customer feedback
o	Correct Answer: B) Delivering small, workable pieces of software frequently
o	Explanation: Incremental delivery allows teams to deliver value early and gather feedback for continuous improvement.
49.	What does the term "self-organizing team" mean in Agile?
o	A) A team that relies on external management
o	B) A team that manages its own work and responsibilities
o	C) A team that works in isolation
o	D) A team that follows strict hierarchical structures
o	Correct Answer: B) A team that manages its own work and responsibilities
o	Explanation: Self-organizing teams have the autonomy to manage their work and make decisions collectively.
50.	What is a key characteristic of Agile project management?
o	A) Rigid adherence to initial plans
o	B) Flexibility to adapt to changing requirements
o	C) Detailed upfront documentation
o	D) Fixed project scope
o	Correct Answer: B) Flexibility to adapt to changing requirements
o	Explanation: Agile project management emphasizes flexibility and adaptability to meet changing requirements.
51.	What is the focus of Lean software development in Agile?
o	A) Increasing project scope
o	B) Reducing waste and improving efficiency
o	C) Extending project timelines
o	D) Increasing project costs
o	Correct Answer: B) Reducing waste and improving efficiency
o	Explanation: Lean software development aims to eliminate waste and optimize processes for better efficiency.
52.	What is the purpose of a sprint planning meeting in Scrum?
o	A) To review project documentation
o	B) To plan the work for the upcoming sprint
o	C) To conduct risk assessments
o	D) To finalize project costs
o	Correct Answer: B) To plan the work for the upcoming sprint
o	Explanation: Sprint planning meetings help teams plan and set goals for the next sprint.
53.	What does "customer collaboration over contract negotiation" mean in Agile?
o	A) Prioritizing customer needs and feedback over strict contract terms
o	B) Ignoring contracts altogether
o	C) Focusing only on contract details
o	D) Avoiding customer feedback
o	Correct Answer: A) Prioritizing customer needs and feedback over strict contract terms
o	Explanation: Agile values customer collaboration and feedback to deliver better products.
54.	What is the main purpose of user stories in Agile?
o	A) To create detailed project plans
o	B) To capture requirements from the end-user perspective
o	C) To conduct risk assessments
o	D) To assign tasks to team members
o	Correct Answer: B) To capture requirements from the end-user perspective
o	Explanation: User stories describe features or functionalities from the user's perspective, helping to understand their needs.
55.	What is the primary benefit of Agile retrospectives?
o	A) Increasing project costs
o	B) Reflecting on the past iteration to identify improvements
o	C) Extending project timelines
o	D) Reducing customer feedback
o	Correct Answer: B) Reflecting on the past iteration to identify improvements
o	Explanation: Retrospectives help teams reflect on their performance and identify areas for improvement.
56.	What is the main focus of continuous delivery in Agile?
o	A) Increasing project scope
o	B) Delivering software changes to production frequently and safely
o	C) Extending project timelines
o	D) Reducing project quality
o	Correct Answer: B) Delivering software changes to production frequently and safely
o	Explanation: Continuous delivery aims to deliver software changes to production frequently and ensure they are safe and reliable.
57.	What is a feature of Agile project management?
o	A) Fixed project scope
o	B) Flexibility to adapt to changes
o	C) Detailed upfront documentation
o	D) Rigid adherence to initial plans
o	Correct Answer: B) Flexibility to adapt to changes
o	Explanation: Agile project management emphasizes flexibility and adaptability to meet changing requirements.
58.	What does the term "iteration" refer to in Agile?
o	A) A detailed project plan
o	B) A time-boxed period of development work
o	C) A project risk assessment
o	D) A method for testing software
o	Correct Answer: B) A time-boxed period of development work
o	Explanation: An iteration (or sprint) is a time-boxed period during which specific work is completed and reviewed.
59.	What is the benefit of a cross-functional team in Agile?
o	A) Specialization in a single skill
o	B) Diverse skills allowing the team to handle different aspects of the project
o	C) Hierarchical structure
o	D) Large team size
o	Correct Answer: B) Diverse skills allowing the team to handle different aspects of the project
o	Explanation: Cross-functional teams have diverse skills, enabling them to complete various project tasks effectively.
60.	What is the purpose of a burndown chart in Agile?
o	A) To track project costs
o	B) To visualize progress and remaining work in a sprint
o	C) To document project requirements
o	D) To assign tasks to team members
o	Correct Answer: B) To visualize progress and remaining work in a sprint
o	Explanation: Burndown charts show the amount of work completed and remaining in a sprint, helping teams track their progress.



"""

# def parse_questions(text):
#     # Split questions based on numbering pattern
#     question_blocks = re.split(r'\d+\.\s+\*\*', text.strip())
    
#     questions = []
    
#     for block in question_blocks:
#         if not block.strip():
#             continue
        
#         # Extract question text, options, answer, and explanation
#         lines = block.split('\n')
#         question_text = lines[0].replace("**", "").strip()

#         options = []
#         answer = None
#         explanation = None

#         for line in lines[1:]:
#             line = line.strip()
#             if line.startswith('**Answer:**'):
#                 answer = line.replace('**Answer:**', '').strip()
#             elif line.startswith('**Explanation:**'):
#                 explanation = line.replace('**Explanation:**', '').strip()
#             elif line:
#                 options.append(line)

#         questions.append({
#             'question': question_text,
#             'options': options,
#             'answer': answer,
#             'explanation': explanation
#         })

#     return questions

# def create_qti(questions, output_path):
#     qti = etree.Element("questestinterop")

#     for i, q in enumerate(questions):
#         item = etree.SubElement(qti, "item", ident=f"q{i+1}", title=f"Question {i+1}")
#         presentation = etree.SubElement(item, "presentation")
        
#         flow = etree.SubElement(presentation, "flow")
        
#         material = etree.SubElement(flow, "material")
#         mattext = etree.SubElement(material, "mattext")
#         mattext.text = q['question']
        
#         response_lid = etree.SubElement(flow, "response_lid", ident="response1", rcardinality="Single")
#         render_choice = etree.SubElement(response_lid, "render_choice")
        
#         for option_id, option in enumerate(q['options'], start=1):
#             response_label = etree.SubElement(render_choice, "response_label", ident=f"option{option_id}")
#             material = etree.SubElement(response_label, "material")
#             mattext = etree.SubElement(material, "mattext")
#             mattext.text = option
        
#         resprocessing = etree.SubElement(item, "resprocessing")
#         outcomes = etree.SubElement(resprocessing, "outcomes")
#         decvar = etree.SubElement(outcomes, "decvar", varname="SCORE", vartype="Decimal")
        
#         correct_resp = etree.SubElement(resprocessing, "respcondition", title="correct")
#         conditionvar = etree.SubElement(correct_resp, "conditionvar")
#         varequal = etree.SubElement(conditionvar, "varequal", respident="response1")
        
#         correct_option_id = q['options'].index(q['answer']) + 1
#         varequal.text = f"option{correct_option_id}"
        
#         setvar = etree.SubElement(correct_resp, "setvar", action="Set")
#         setvar.text = "100"
        
#         displayfeedback = etree.SubElement(correct_resp, "displayfeedback", feedbacktype="Response", linkrefid="correct_fb")

#         incorrect_resp = etree.SubElement(resprocessing, "respcondition", title="incorrect")
#         conditionvar_incorrect = etree.SubElement(incorrect_resp, "conditionvar")
#         other = etree.SubElement(conditionvar_incorrect, "other")
        
#         setvar_incorrect = etree.SubElement(incorrect_resp, "setvar", action="Set")
#         setvar_incorrect.text = "0"

#         displayfeedback_incorrect = etree.SubElement(incorrect_resp, "displayfeedback", feedbacktype="Response", linkrefid="incorrect_fb")

#         # Feedback elements
#         itemfeedback_correct = etree.SubElement(item, "itemfeedback", ident="correct_fb")
#         flow_mat_correct = etree.SubElement(itemfeedback_correct, "flow_mat")
#         material_correct = etree.SubElement(flow_mat_correct, "material")
#         mattext_correct = etree.SubElement(material_correct, "mattext")
#         mattext_correct.text = "Correct!"

#         itemfeedback_incorrect = etree.SubElement(item, "itemfeedback", ident="incorrect_fb")
#         flow_mat_incorrect = etree.SubElement(itemfeedback_incorrect, "flow_mat")
#         material_incorrect = etree.SubElement(flow_mat_incorrect, "material")
#         mattext_incorrect = etree.SubElement(material_incorrect, "mattext")
#         mattext_incorrect.text = q['explanation'] or "Incorrect, please review the explanation."

#     tree = etree.ElementTree(qti)
#     with open(output_path, 'wb') as f:
#         tree.write(f, pretty_print=True, xml_declaration=True, encoding='UTF-8')

# # Example usage
# questions = parse_questions(questions_text)
# qti_file = 'questions.qti'    # Output QTI file path

# create_qti(questions, qti_file)


def parse_questions(text):
    # Split questions based on numbering pattern
    question_blocks = re.split(r'\d+\.\s+\*\*', text.strip())

    questions = []

    for block in question_blocks:
        if not block.strip():
            continue

        # Extract question text, options, answer, and explanation
        lines = block.strip().split('\n')
        question_text = lines[0].replace("**", "").strip()

        options = []
        answer = None
        explanation = None

        for line in lines[1:]:
            line = line.strip()
            if line.startswith('**Answer:**'):
                answer = line.replace('**Answer:**', '').strip()
            elif line.startswith('**Explanation:**'):
                explanation = line.replace('**Explanation:**', '').strip()
            elif line:
                options.append(line)

        # Ensure answer exists in options
        if answer not in options:
            print(f"Warning: The answer '{answer}' not found in options for question: {question_text}")
            continue

        questions.append({
            'question': question_text,
            'options': options,
            'answer': answer,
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
            correct_option_id = q['options'].index(q['answer']) + 1
            varequal.text = f"option{correct_option_id}"
        except ValueError as e:
            print(f"Error: Answer '{q['answer']}' not found in options for question: {q['question']}")
            continue

        setvar = etree.SubElement(correct_resp, "setvar", action="Set")
        setvar.text = "100"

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
