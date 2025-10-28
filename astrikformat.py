from lxml import etree
import re

# Define your questions as a string
questions_text = """

**What is the primary goal of certification in enterprise systems?**
    a) To increase system complexity  
    b) To ensure that the system meets predefined standards and requirements  
    c) To reduce system costs  
    d) To improve user interface design  
    **Answer:** b) To ensure that the system meets predefined standards and requirements  
    **Explanation:** Certification verifies that an enterprise system meets specific standards and requirements, ensuring its reliability and security.

2. **Which of the following is a common framework used for the certification and accreditation of enterprise systems?**
    a) ITIL  
    b) NIST Risk Management Framework (RMF)  
    c) Agile  
    d) COBIT  
    **Answer:** b) NIST Risk Management Framework (RMF)  
    **Explanation:** The NIST RMF is a widely used framework for the certification and accreditation of enterprise systems, focusing on risk management.

3. **What is the primary purpose of accreditation in enterprise systems?**
    a) To certify the system's hardware components  
    b) To formally recognize that a system operates securely within a specific environment  
    c) To develop new software applications  
    d) To manage project risks  
    **Answer:** b) To formally recognize that a system operates securely within a specific environment  
    **Explanation:** Accreditation is the formal recognition that an enterprise system operates securely and meets all necessary requirements within a given environment.

4. **Which phase of the Risk Management Framework involves the initial categorization of the information system?**
    a) Select  
    b) Categorize  
    c) Implement  
    d) Monitor  
    **Answer:** b) Categorize  
    **Explanation:** The "Categorize" phase involves determining the impact level of the information system based on the information it processes.

5. **What is the main focus of the 'Select' step in the RMF?**
    a) Monitoring the security controls  
    b) Selecting appropriate security controls for the system  
    c) Implementing security measures  
    d) Authorizing the system for operation  
    **Answer:** b) Selecting appropriate security controls for the system  
    **Explanation:** The "Select" step involves choosing the security controls that are appropriate for the system's impact level.

6. **Which document provides a comprehensive view of an information system's security posture?**
    a) System Security Plan (SSP)  
    b) Project Charter  
    c) Risk Register  
    d) Service Level Agreement (SLA)  
    **Answer:** a) System Security Plan (SSP)  
    **Explanation:** The SSP details the security requirements and controls implemented in the information system, providing a comprehensive view of its security posture.

7. **What is the purpose of continuous monitoring in the RMF process?**
    a) To implement initial security controls  
    b) To ensure ongoing assessment and monitoring of the security controls  
    c) To select security controls  
    d) To decommission the system  
    **Answer:** b) To ensure ongoing assessment and monitoring of the security controls  
    **Explanation:** Continuous monitoring ensures that the security controls remain effective and are updated as necessary to address emerging threats.

8. **Which phase of the RMF involves the actual implementation of the security controls?**
    a) Categorize  
    b) Implement  
    c) Assess  
    d) Authorize  
    **Answer:** b) Implement  
    **Explanation:** The "Implement" phase involves putting the selected security controls into place within the information system.

9. **What is the primary goal of the 'Assess' step in the RMF?**
    a) To monitor the security controls  
    b) To evaluate the effectiveness of the security controls  
    c) To categorize the information system  
    d) To decommission the system  
    **Answer:** b) To evaluate the effectiveness of the security controls  
    **Explanation:** The "Assess" step involves evaluating the effectiveness of the security controls to ensure they adequately protect the information system.

10. **What is an Authority to Operate (ATO)?**
    a) A certification for software development  
    b) An authorization for a system to operate based on a risk assessment  
    c) A project management tool  
    d) A data encryption technique  
    **Answer:** b) An authorization for a system to operate based on a risk assessment  
    **Explanation:** An ATO is a formal declaration that an information system is authorized to operate based on an acceptable level of risk.

11. **Which document outlines the responsibilities and expected performance standards between a service provider and a client?**
    a) System Security Plan (SSP)  
    b) Service Level Agreement (SLA)  
    c) Risk Management Plan  
    d) Project Charter  
    **Answer:** b) Service Level Agreement (SLA)  
    **Explanation:** An SLA defines the service expectations, responsibilities, and performance metrics agreed upon between a service provider and a client.

12. **What is the primary purpose of a security control assessment (SCA)?**
    a) To implement security controls  
    b) To evaluate the effectiveness of security controls  
    c) To categorize the information system  
    d) To authorize the system for operation  
    **Answer:** b) To evaluate the effectiveness of security controls  
    **Explanation:** An SCA assesses the effectiveness of security controls to ensure they are functioning as intended and adequately protecting the system.

13. **Which of the following is a key benefit of the certification process in enterprise systems?**
    a) Increased system complexity  
    b) Assurance of compliance with security standards  
    c) Higher operational costs  
    d) Reduced system performance  
    **Answer:** b) Assurance of compliance with security standards  
    **Explanation:** Certification provides assurance that the system meets security standards and complies with relevant regulations.

14. **What is the role of a Designated Approving Authority (DAA) in the RMF process?**
    a) To implement security controls  
    b) To authorize the system to operate  
    c) To develop the system security plan  
    d) To perform security control assessments  
    **Answer:** b) To authorize the system to operate  
    **Explanation:** The DAA is responsible for formally authorizing an information system to operate based on the assessed risk and security posture.

15. **Which phase of the RMF involves the preparation of a Plan of Action and Milestones (POA&M)?**
    a) Categorize  
    b) Implement  
    c) Assess  
    d) Authorize  
    **Answer:** d) Authorize  
    **Explanation:** The POA&M is developed during the "Authorize" phase to document identified weaknesses and outline plans for addressing them.

16. **What is the primary objective of the 'Monitor' phase in the RMF?**
    a) To implement security controls  
    b) To authorize the system for operation  
    c) To ensure the ongoing effectiveness of security controls  
    d) To categorize the information system  
    **Answer:** c) To ensure the ongoing effectiveness of security controls  
    **Explanation:** The "Monitor" phase involves continuously monitoring the security controls to ensure they remain effective and address new threats.

17. **What is a System Security Plan (SSP)?**
    a) A project management tool  
    b) A document that outlines the security requirements and controls for an information system  
    c) A network diagram  
    d) An encryption algorithm  
    **Answer:** b) A document that outlines the security requirements and controls for an information system  
    **Explanation:** The SSP details the security controls and requirements for an information system, ensuring its protection and compliance.

18. **Which type of assessment is performed to verify that security controls are implemented correctly and effectively?**
    a) Vulnerability assessment  
    b) Security control assessment (SCA)  
    c) Risk assessment  
    d) Penetration testing  
    **Answer:** b) Security control assessment (SCA)  
    **Explanation:** An SCA evaluates whether security controls are correctly implemented and functioning as intended.

19. **What is the purpose of a Continuous Monitoring Strategy (CMS)?**
    a) To categorize the information system  
    b) To ensure ongoing awareness of security control effectiveness  
    c) To implement initial security controls  
    d) To authorize the system for operation  
    **Answer:** b) To ensure ongoing awareness of security control effectiveness  
    **Explanation:** A CMS provides a strategy for continuous monitoring of security controls to maintain awareness of their effectiveness and address emerging threats.

20. **Which of the following best describes a security assessment report (SAR)?**
    a) A document outlining the implementation of security controls  
    b) A detailed report on the findings from a security control assessment  
    c) A network configuration guide  
    d) A data encryption protocol  
    **Answer:** b) A detailed report on the findings from a security control assessment  
    **Explanation:** An SAR provides a comprehensive report on the findings from an assessment of security controls, highlighting strengths and weaknesses.

21. **What is the primary purpose of a vulnerability assessment in enterprise systems?**
    a) To implement security controls  
    b) To identify and evaluate security weaknesses in the system  
    c) To categorize the information system  
    d) To authorize the system for operation  
    **Answer:** b) To identify and evaluate security weaknesses in the system  
    **Explanation:** A vulnerability assessment identifies and evaluates security weaknesses that could be exploited, helping to enhance system security.

22. **Which framework provides guidelines for federal agencies to manage and secure information systems?**
    a) ITIL  
    b) COBIT  
    c) NIST  
    d) PRINCE2  
    **Answer:** c) NIST  
    **Explanation:** The National Institute of Standards and Technology (NIST) provides guidelines and frameworks, such as the RMF, for managing and securing information systems in federal agencies.

23. **What is the primary function of a risk assessment in the RMF process?**
    a) To select security controls  
    b) To evaluate and prioritize risks to the information system  
    c) To implement security measures  
    d) To authorize the system for operation  
    **Answer:** b) To evaluate and prioritize risks to the information system  
    **Explanation:** A risk assessment identifies and prioritizes risks to the information system, helping to determine appropriate security controls and mitigation strategies.

24. **What is the purpose of a security categorization in the RMF?**
    a) To assign a risk level to the information system  
    b) To develop a system security plan  
    c) To implement security controls  
    d) To decommission the system  
    **Answer:** a) To assign a risk level to the information system  
    **Explanation:** Security categorization determines the impact level of the information system, guiding the selection of appropriate security controls.

25. **Which document outlines the specific security controls and procedures implemented for an information system?**
    a) System Security Plan (SSP)  
    b) Project Charter  
    c) Service Level Agreement (SLA)  
    d) Risk Register  
    **Answer:** a) System Security Plan (SSP)  
    **Explanation:** The SSP details the security controls and procedures implemented to protect the information system.

26. **What is the role of the Authorizing Official (AO) in the RMF process?**
    a) To implement security controls  
    b) To perform security control assessments  
    c) To authorize the system to operate based on the risk assessment  
    d) To develop the system security plan  
    **Answer:** c) To authorize the system to operate based on the risk assessment  
    **Explanation:** The AO is responsible for making the formal decision to authorize the system to operate based on the evaluated risks.

27. **What is the purpose of penetration testing in the context of enterprise system security?**
    a) To develop security controls  
    b) To simulate cyber-attacks and identify security vulnerabilities  
    c) To authorize the system for operation  
    d) To monitor the performance of security controls  
    **Answer:** b) To simulate cyber-attacks and identify security vulnerabilities  
    **Explanation:** Penetration testing involves simulating cyber-attacks to identify and address security vulnerabilities in the system.

28. **Which phase of the RMF involves the decommissioning of an information system?**
    a) Implement  
    b) Assess  
    c) Monitor  
    d) Dispose  
    **Answer:** d) Dispose  
    **Explanation:** The "Dispose" phase involves the secure decommissioning and disposal of an information system at the end of its lifecycle.

29. **What is the primary purpose of a security control assessment (SCA)?**
    a) To monitor system performance  
    b) To evaluate the effectiveness of security controls  
    c) To categorize the information system  
    d) To authorize the system for operation  
    **Answer:** b) To evaluate the effectiveness of security controls  
    **Explanation:** An SCA assesses the effectiveness of security controls to ensure they are functioning as intended and adequately protecting the system.

30. **What is a Plan of Action and Milestones (POA&M)?**
    a) A project management tool  
    b) A document that outlines corrective actions for identified security weaknesses  
    c) A system architecture diagram  
    d) A service level agreement  
    **Answer:** b) A document that outlines corrective actions for identified security weaknesses  
    **Explanation:** The POA&M details the corrective actions needed to address identified security weaknesses and their planned completion dates.

31. **Which of the following best describes an Authority to Operate (ATO)?**
    a) A certification for hardware components  
    b) A formal authorization for a system to operate based on risk assessment  
    c) A project management methodology  
    d) A data encryption technique  
    **Answer:** b) A formal authorization for a system to operate based on risk assessment  
    **Explanation:** An ATO is a formal declaration that an information system is authorized to operate based on an acceptable level of risk.


32. **What is the primary goal of the 'Monitor' step in the RMF?**
    a) To implement initial security controls  
    b) To continuously assess and improve the effectiveness of security controls  
    c) To categorize the information system  
    d) To authorize the system for operation  
    **Answer:** b) To continuously assess and improve the effectiveness of security controls  
    **Explanation:** The "Monitor" step involves ongoing assessment and improvement of security controls to ensure they remain effective and address new threats.

33. **Which document is essential for detailing the security measures and responsibilities during the system's operational phase?**
    a) Project Charter  
    b) System Security Plan (SSP)  
    c) Service Level Agreement (SLA)  
    d) Business Impact Analysis (BIA)  
    **Answer:** b) System Security Plan (SSP)  
    **Explanation:** The SSP outlines the security measures and responsibilities for maintaining the system's security during its operational phase.

34. **What is the role of a vulnerability scan in enterprise system security?**
    a) To provide detailed risk assessment reports  
    b) To identify potential security vulnerabilities in the system  
    c) To develop security policies  
    d) To authorize the system for operation  
    **Answer:** b) To identify potential security vulnerabilities in the system  
    **Explanation:** A vulnerability scan detects and identifies potential security weaknesses in the system that need to be addressed.

35. **Which step in the RMF process focuses on the risk determination and decision-making to authorize a system?**
    a) Categorize  
    b) Select  
    c) Authorize  
    d) Implement  
    **Answer:** c) Authorize  
    **Explanation:** The "Authorize" step involves determining the risk and making a formal decision to authorize the system to operate.

36. **What is the significance of a Security Control Assessor (SCA) in the RMF process?**
    a) To implement security controls  
    b) To authorize the system for operation  
    c) To evaluate the effectiveness of security controls  
    d) To monitor system performance  
    **Answer:** c) To evaluate the effectiveness of security controls  
    **Explanation:** An SCA is responsible for assessing the effectiveness of security controls to ensure they protect the system as intended.

37. **Which of the following is an example of a technical control in enterprise system security?**
    a) Security policies  
    b) User training  
    c) Firewalls  
    d) Business continuity planning  
    **Answer:** c) Firewalls  
    **Explanation:** Firewalls are technical controls that protect the system by filtering network traffic and blocking unauthorized access.

38. **What is the primary purpose of a Business Impact Analysis (BIA)?**
    a) To assess the potential impacts of disruptions on business operations  
    b) To implement security controls  
    c) To monitor system performance  
    d) To authorize the system for operation  
    **Answer:** a) To assess the potential impacts of disruptions on business operations  
    **Explanation:** A BIA evaluates the potential effects of disruptions on business operations, helping to develop effective recovery strategies.

39. **Which phase of the RMF involves decommissioning and securely disposing of an information system?**
    a) Monitor  
    b) Dispose  
    c) Implement  
    d) Authorize  
    **Answer:** b) Dispose  
    **Explanation:** The "Dispose" phase involves securely decommissioning and disposing of an information system at the end of its lifecycle.

40. **What is the purpose of implementing security controls in the RMF process?**
    a) To monitor system performance  
    b) To reduce the likelihood and impact of security risks  
    c) To authorize the system for operation  
    d) To decommission the system  
    **Answer:** b) To reduce the likelihood and impact of security risks  
    **Explanation:** Implementing security controls helps to mitigate security risks by reducing their likelihood and potential impact on the system.

41. **Which type of security control is focused on organizational policies and procedures?**
    a) Technical controls  
    b) Management controls  
    c) Operational controls  
    d) Physical controls  
    **Answer:** b) Management controls  
    **Explanation:** Management controls focus on the organization's policies, procedures, and governance practices to manage and reduce security risks.

42. **What is the purpose of a Security Authorization Package (SAP)?**
    a) To implement security controls  
    b) To provide a comprehensive overview of the system’s security posture for authorization decisions  
    c) To develop security policies  
    d) To monitor system performance  
    **Answer:** b) To provide a comprehensive overview of the system’s security posture for authorization decisions  
    **Explanation:** The SAP includes documents like the SSP, SAR, and POA&M, providing a comprehensive overview for making authorization decisions.

43. **What is the purpose of continuous monitoring in the RMF?**
    a) To implement security controls  
    b) To ensure the security controls remain effective over time  
    c) To authorize the system for operation  
    d) To decommission the system  
    **Answer:** b) To ensure the security controls remain effective over time  
    **Explanation:** Continuous monitoring involves regularly assessing the security controls to ensure they continue to protect the system effectively.

44. **Which document outlines specific corrective actions for identified security weaknesses?**
    a) System Security Plan (SSP)  
    b) Security Assessment Report (SAR)  
    c) Plan of Action and Milestones (POA&M)  
    d) Business Impact Analysis (BIA)  
    **Answer:** c) Plan of Action and Milestones (POA&M)  
    **Explanation:** The POA&M details corrective actions and timelines for addressing identified security weaknesses.

45. **What is the role of penetration testing in the context of enterprise system security?**
    a) To evaluate the performance of security controls  
    b) To simulate cyber-attacks and identify security vulnerabilities  
    c) To authorize the system for operation  
    d) To develop security policies  
    **Answer:** b) To simulate cyber-attacks and identify security vulnerabilities  
    **Explanation:** Penetration testing involves simulating attacks to identify and address security vulnerabilities in the system.

46. **Which phase of the RMF involves the selection of security controls based on the system’s impact level?**
    a) Implement  
    b) Categorize  
    c) Select  
    d) Authorize  
    **Answer:** c) Select  
    **Explanation:** The "Select" phase involves choosing appropriate security controls based on the system's impact level and risk assessment.

47. **What is a Security Control Assessor (SCA) responsible for in the RMF process?**
    a) Implementing security controls  
    b) Authorizing the system for operation  
    c) Evaluating the effectiveness of security controls  
    d) Developing security policies  
    **Answer:** c) Evaluating the effectiveness of security controls  
    **Explanation:** An SCA assesses the effectiveness of security controls to ensure they protect the system as intended.

48. **Which document provides detailed findings from a security control assessment?**
    a) System Security Plan (SSP)  
    b) Security Assessment Report (SAR)  
    c) Service Level Agreement (SLA)  
    d) Project Charter  
    **Answer:** b) Security Assessment Report (SAR)  
    **Explanation:** The SAR provides detailed findings from a security control assessment, highlighting strengths and weaknesses.

49. **What is the primary objective of a Plan of Action and Milestones (POA&M)?**
    a) To authorize the system for operation  
    b) To outline corrective actions for identified security weaknesses  
    c) To develop security controls  
    d) To monitor system performance  
    **Answer:** b) To outline corrective actions for identified security weaknesses  
    **Explanation:** The POA&M details corrective actions needed to address identified security weaknesses and their planned completion dates.

50. **Which step in the RMF process involves evaluating the risk to the information system and making a decision to authorize its operation?**
    a) Categorize  
    b) Implement  
    c) Authorize  
    d) Monitor  
    **Answer:** c) Authorize  
    **Explanation:** The "Authorize" step involves evaluating the risk and making a formal decision to authorize the system to operate.

51. **What is the primary purpose of a Business Impact Analysis (BIA)?**
    a) To develop security controls  
    b) To assess the potential impacts of disruptions on business operations  
    c) To monitor system performance  
    d) To authorize the system for operation  
    **Answer:** b) To assess the potential impacts of disruptions on business operations  
    **Explanation:** A BIA evaluates the potential effects of disruptions on business operations, helping to develop effective recovery strategies.

52. **Which phase of the RMF involves the decommissioning and secure disposal of an information system?**
    a) Monitor  
    b) Dispose  
    c) Implement  
    d) Authorize  
    **Answer:** b) Dispose  
    **Explanation:** The "Dispose" phase involves securely decommissioning and disposing of an information system at the end of its lifecycle.

53. **What is the purpose of a vulnerability scan in enterprise system security?**
    a) To provide detailed risk assessment reports  
    b) To identify potential security vulnerabilities in the system  
    c) To develop security policies  
    d) To authorize the system for operation  
    **Answer:** b) To identify potential security vulnerabilities in the system  
    **Explanation:** A vulnerability scan detects and identifies potential security weaknesses in the system that need to be addressed.



54. **Which type of security control is focused on organizational policies and procedures?**
    a) Technical controls  
    b) Management controls  
    c) Operational controls  
    d) Physical controls  
    **Answer:** b) Management controls  
    **Explanation:** Management controls focus on the organization's policies, procedures, and governance practices to manage and reduce security risks.

55. **What is the primary purpose of a risk assessment in the RMF process?**
    a) To select security controls  
    b) To evaluate and prioritize risks to the information system  
    c) To implement security measures  
    d) To authorize the system for operation  
    **Answer:** b) To evaluate and prioritize risks to the information system  
    **Explanation:** A risk assessment identifies and prioritizes risks to the information system, helping to determine appropriate security controls and mitigation strategies.

56. **Which document outlines the specific security controls and procedures implemented for an information system?**
    a) System Security Plan (SSP)  
    b) Project Charter  
    c) Service Level Agreement (SLA)  
    d) Risk Register  
    **Answer:** a) System Security Plan (SSP)  
    **Explanation:** The SSP details the security controls and procedures implemented to protect the information system.

57. **What is the role of the Authorizing Official (AO) in the RMF process?**
    a) To implement security controls  
    b) To perform security control assessments  
    c) To authorize the system to operate based on the risk assessment  
    d) To develop the system security plan  
    **Answer:** c) To authorize the system to operate based on the risk assessment  
    **Explanation:** The AO is responsible for making the formal decision to authorize the system to operate based on the evaluated risks.

58. **What is the purpose of penetration testing in the context of enterprise system security?**
    a) To develop security controls  
    b) To simulate cyber-attacks and identify security vulnerabilities  
    c) To authorize the system for operation  
    d) To monitor the performance of security controls  
    **Answer:** b) To simulate cyber-attacks and identify security vulnerabilities  
    **Explanation:** Penetration testing involves simulating cyber-attacks to identify and address security vulnerabilities in the system.

59. **Which phase of the RMF involves the selection of security controls based on the system’s impact level?**
    a) Implement  
    b) Categorize  
    c) Select  
    d) Authorize  
    **Answer:** c) Select  
    **Explanation:** The "Select" phase involves choosing appropriate security controls based on the system's impact level and risk assessment.

60. **What is a Security Control Assessor (SCA) responsible for in the RMF process?**
    a) Implementing security controls  
    b) Authorizing the system for operation  
    c) Evaluating the effectiveness of security controls  
    d) Developing security policies  
    **Answer:** c) Evaluating the effectiveness of security controls  
    **Explanation:** An SCA assesses the effectiveness of security controls to ensure they protect the system as intended.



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
