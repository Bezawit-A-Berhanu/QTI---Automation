from lxml import etree
import re

# Define your questions as a string
questions_text = """

1. What is the primary goal of project management in public and nonprofit organizations?
    a) Maximizing profits  
    b) Achieving organizational missions and goals  
    c) Reducing project costs  
    d) Increasing market share  
    Answer: b) Achieving organizational missions and goals  
    Explanation: Public and nonprofit project management focuses on achieving the organization's mission and delivering public value rather than maximizing profits.

2. Which document formally authorizes a public or nonprofit project?
    a) Project Charter  
    b) Budget Plan  
    c) Stakeholder Analysis  
    d) Risk Management Plan  
    Answer: a) Project Charter  
    Explanation: The project charter is a formal document that authorizes the project and provides an overview of objectives, scope, and stakeholders.

3. What is the significance of stakeholder engagement in public and nonprofit projects?
    a) It reduces project costs  
    b) It ensures that stakeholder needs and interests are addressed  
    c) It simplifies project scope  
    d) It limits stakeholder involvement  
    Answer: b) It ensures that stakeholder needs and interests are addressed  
    Explanation: Engaging stakeholders helps ensure their needs and interests are considered, leading to better project outcomes and increased support.

4. Which tool is commonly used for scheduling tasks in public and nonprofit projects?
    a) Fishbone Diagram  
    b) SWOT Analysis  
    c) Gantt Chart  
    d) Risk Register  
    Answer: c) Gantt Chart  
    Explanation: A Gantt Chart is a visual tool used for scheduling tasks, showing the timeline and dependencies of project activities.

5. What is the role of a project manager in public and nonprofit organizations?
    a) To focus solely on cost management  
    b) To coordinate and integrate various project components  
    c) To maximize profits  
    d) To perform all tasks themselves  
    Answer: b) To coordinate and integrate various project components  
    Explanation: The project manager's role involves coordinating different project elements and managing their integration to achieve the project goals.

6. What is a key difference between public and nonprofit project management compared to private sector projects?
    a) Focus on profit maximization  
    b) Emphasis on organizational mission and public value  
    c) Limited stakeholder involvement  
    d) Standardized procedures  
    Answer: b) Emphasis on organizational mission and public value  
    Explanation: Public and nonprofit projects emphasize achieving organizational missions and delivering public value, rather than focusing on profit maximization.

7. What is the purpose of a project scope statement?
    a) To increase project costs  
    b) To document the project’s objectives, deliverables, and boundaries  
    c) To evaluate project risks  
    d) To schedule project tasks  
    Answer: b) To document the project’s objectives, deliverables, and boundaries  
    Explanation: The project scope statement clearly defines what the project will and will not include, providing a baseline for decision-making and project management.

8. Which of the following is a benefit of having a comprehensive project management plan?
    a) Increased project complexity  
    b) Clear guidelines for executing and controlling the project  
    c) Reduced stakeholder involvement  
    d) Simplified project scope  
    Answer: b) Clear guidelines for executing and controlling the project  
    Explanation: A comprehensive project management plan provides clear instructions and guidelines for how the project will be executed, monitored, and controlled.
    9. What is the significance of a project baseline?
    a) The project start date  
    b) A fixed schedule, budget, and scope used for comparison  
    c) A list of project stakeholders  
    d) The project end date  
    Answer: b) A fixed schedule, budget, and scope used for comparison  
    Explanation: A project baseline is used to measure project performance against the original plan.

10. What is the purpose of integrated change control in project management?
    a) To simplify project tasks  
    b) To manage changes in a coordinated manner, ensuring they are aligned with project objectives  
    c) To reduce project scope  
    d) To increase project costs  
    Answer: b) To manage changes in a coordinated manner, ensuring they are aligned with project objectives  
    Explanation: Integrated change control ensures that all changes are evaluated, approved, and integrated into the project in a way that maintains alignment with project goals.

11. How does risk management contribute to managing public and nonprofit projects?
    a) By eliminating all risks  
    b) By identifying and mitigating risks that can affect project success  
    c) By increasing project scope  
    d) By reducing project costs  
    Answer: b) By identifying and mitigating risks that can affect project success  
    Explanation: Risk management identifies potential risks and implements measures to mitigate their impact on the project's success.

12. What is the role of communication management in public and nonprofit projects?
    a) To reduce project costs  
    b) To ensure all stakeholders are informed and engaged  
    c) To simplify project tasks  
    d) To eliminate project risks  
    Answer: b) To ensure all stakeholders are informed and engaged  
    Explanation: Effective communication management ensures that all stakeholders are kept informed and engaged, which is essential for successful project outcomes.

13. Which document is typically used to initiate a change request in public and nonprofit projects?
    a) Project Charter  
    b) Change Request Form  
    c) Risk Management Plan  
    d) Quality Control Plan  
    Answer: b) Change Request Form  
    Explanation: A Change Request Form is used to formally propose changes to the project scope, schedule, budget, or other aspects.

14. What is the primary purpose of a project status report?
    a) To define project scope  
    b) To provide updates on project progress to stakeholders  
    c) To schedule project tasks  
    d) To evaluate project risks  
    Answer: b) To provide updates on project progress to stakeholders  
    Explanation: A project status report keeps stakeholders informed about the current state of the project, including progress, issues, and upcoming tasks.

15. What is the benefit of using earned value management (EVM) in public and nonprofit projects?
    a) It simplifies project tasks  
    b) It provides a comprehensive view of project performance by integrating scope, schedule, and cost  
    c) It eliminates project risks  
    d) It reduces project scope  
    Answer: b) It provides a comprehensive view of project performance by integrating scope, schedule, and cost  
    Explanation: Earned Value Management (EVM) integrates project scope, schedule, and cost to provide a detailed view of project performance and progress.

16. What is the primary function of a project integration management plan?
    a) To define project scope  
    b) To describe how project integration will be planned, executed, and controlled  
    c) To evaluate project risks  
    d) To schedule project tasks  
    Answer: b) To describe how project integration will be planned, executed, and controlled  
    Explanation: A project integration management plan outlines the processes and activities required to ensure all project components are effectively coordinated and integrated.
    
17. Which tool helps in tracking the completion of project tasks and milestones?
    a) Fishbone Diagram  
    b) SWOT Analysis  
    c) Gantt Chart  
    d) Risk Register  
    Answer: c) Gantt Chart  
    Explanation: A Gantt Chart is a visual tool that helps in tracking the completion of tasks and milestones, showing their dependencies and timelines.

18. What is a project deliverable?
    a) A detailed project plan  
    b) An output or result that must be completed to finish a project  
    c) A project risk assessment  
    d) A project stakeholder list  
    Answer: b) An output or result that must be completed to finish a project  
    Explanation: A project deliverable is a tangible or intangible product or result that must be produced to complete a project successfully.

19. What is the significance of a project kickoff meeting?
    a) It concludes the project  
    b) It initiates the project and aligns the team on goals and expectations  
    c) It evaluates project risks  
    d) It schedules project tasks  
    Answer: b) It initiates the project and aligns the team on goals and expectations  
    Explanation: A project kickoff meeting sets the stage for the project, ensuring that all team members understand the objectives, roles, and expectations.

20. Which process ensures that project work is aligned with the project management plan?
    a) Scope definition  
    b) Quality control  
    c) Integrated change control  
    d) Risk management  
    Answer: c) Integrated change control  
    Explanation: Integrated change control ensures that all changes are managed and that project work remains aligned with the project management plan.

21. How does risk management contribute to managing project complexity?
    a) By eliminating all risks  
    b) By identifying, analyzing, and mitigating risks that could impact the project  
    c) By simplifying project tasks  
    d) By reducing project scope  
    Answer: b) By identifying, analyzing, and mitigating risks that could impact the project  
    Explanation: Effective risk management helps anticipate potential issues and plan for their mitigation, thereby managing project complexity.


22. What is the primary purpose of a project scope statement?
    a) To increase project costs  
    b) To document the project’s objectives, deliverables, and boundaries  
    c) To evaluate project risks  
    d) To schedule project tasks  
    Answer: b) To document the project’s objectives, deliverables, and boundaries  
    Explanation: The project scope statement clearly defines what the project will and will not include, providing a baseline for decision-making and project management.

23. Which of the following is a benefit of having a comprehensive project management plan?
    a) Increased project complexity  
    b) Clear guidelines for executing and controlling the project  
    c) Reduced stakeholder involvement  
    d) Simplified project scope  
    Answer: b) Clear guidelines for executing and controlling the project  
    Explanation: A comprehensive project management plan provides clear instructions and guidelines for how the project will be executed, monitored, and controlled.

24. What is the significance of a project baseline?
    a) The project start date  
    b) A fixed schedule, budget, and scope used for comparison  
    c) A list of project stakeholders  
    d) The project end date  
    Answer: b) A fixed schedule, budget, and scope used for comparison  
    Explanation: A project baseline is used to measure project performance against the original plan.
25. What is the purpose of integrated change control in project management?
    a) To simplify project tasks  
    b) To manage changes in a coordinated manner, ensuring they are aligned with project objectives  
    c) To reduce project scope  
    d) To increase project costs  
    Answer: b) To manage changes in a coordinated manner, ensuring they are aligned with project objectives  
    Explanation: Integrated change control ensures that all changes are evaluated, approved, and integrated into the project in a way that maintains alignment with project goals.

26. How does risk management contribute to managing public and nonprofit projects?
    a) By eliminating all risks  
    b) By identifying and mitigating risks that can affect project success  
    c) By increasing project scope  
    d) By reducing project costs  
    Answer: b) By identifying and mitigating risks that can affect project success  
    Explanation: Risk management identifies potential risks and implements measures to mitigate their impact on the project's success.

27. What is the role of communication management in public and nonprofit projects?
    a) To reduce project costs  
    b) To ensure all stakeholders are informed and engaged  
    c) To simplify project tasks  
    d) To eliminate project risks  
    Answer: b) To ensure all stakeholders are informed and engaged  
    Explanation: Effective communication management ensures that all stakeholders are kept informed and engaged, which is essential for successful project outcomes.

28. Which document is typically used to initiate a change request in public and nonprofit projects?
    a) Project Charter  
    b) Change Request Form  
    c) Risk Management Plan  
    d) Quality Control Plan  
    Answer: b) Change Request Form  
    Explanation: A Change Request Form is used to formally propose changes to the project scope, schedule, budget, or other aspects.

29. What is the primary purpose of a project status report?
    a) To define project scope  
    b) To provide updates on project progress to stakeholders  
    c) To schedule project tasks  
    d) To evaluate project risks  
    Answer: b) To provide updates on project progress to stakeholders  
    Explanation: A project status report keeps stakeholders informed about the current state of the project, including progress, issues, and upcoming tasks.

30. What is the benefit of using earned value management (EVM) in public and nonprofit projects?
    a) It simplifies project tasks  
    b) It provides a comprehensive view of project performance by integrating scope, schedule, and cost  
    c) It eliminates project risks  
    d) It reduces project scope  
    Answer: b) It provides a comprehensive view of project performance by integrating scope, schedule, and cost  
    Explanation: Earned Value Management (EVM) integrates project scope, schedule, and cost to provide a detailed view of project performance and progress.

31. What is the primary function of a project integration management plan?
    a) To define project scope  
    b) To describe how project integration will be planned, executed, and controlled  
    c) To evaluate project risks  
    d) To schedule project tasks  
    Answer: b) To describe how project integration will be planned, executed, and controlled  
    Explanation: A project integration management plan outlines the processes and activities required to ensure all project components are effectively coordinated and integrated.

32. Which tool helps in tracking the completion of project tasks and milestones?
    a) Fishbone Diagram  
    b) SWOT Analysis  
    c) Gantt Chart  
    d) Risk Register  
    Answer: c) Gantt Chart  
    Explanation: A Gantt Chart is a visual tool that helps in tracking the completion of tasks and milestones, showing their dependencies and timelines.

33. What is a project deliverable?
    a) A detailed project plan  
    b) An output or result that must be completed to finish a project  
    c) A project risk assessment  
    d) A project stakeholder list  
    Answer: b) An output or result that must be completed to finish a project  
    Explanation: A project deliverable is a tangible or intangible product or result that must be produced to complete a project successfully.

34. What is the significance of a project kickoff meeting?
    a) It concludes the project  
    b) It initiates the project and aligns the team on goals and expectations  
    c) It evaluates project risks  
    d) It schedules project tasks  
    Answer: b) It initiates the project and aligns the team on goals and expectations  
    Explanation: A project kickoff meeting sets the stage for the project, ensuring that all team members understand the objectives, roles, and expectations.

35. Which process ensures that project work is aligned with the project management plan?
    a) Scope definition  
    b) Quality control  
    c) Integrated change control  
    d) Risk management  
    Answer: c) Integrated change control  
    Explanation: Integrated change control ensures that all changes are managed and that project work remains aligned with the project management plan.

36. How does risk management contribute to managing project complexity?
    a) By eliminating all risks  
    b) By identifying, analyzing, and mitigating risks that could impact the project  
    c) By simplifying project tasks  
    d) By reducing project scope  
    Answer: b) By identifying, analyzing, and mitigating risks that could impact the project  
    Explanation: Effective risk management helps anticipate potential issues and plan for their mitigation, thereby managing project complexity.

37. What is a primary challenge in managing public and nonprofit projects?
    a) Limited scope  
    b) Simple stakeholder requirements  
    c) High degree of interdependencies and coordination required  
    d) Standardized procedures  
    Answer: c) High degree of interdependencies and coordination required  
    Explanation: Public and nonprofit projects often involve complex interdependencies and require extensive coordination among various stakeholders and tasks.

38. What is the role of a project manager in managing complexity?
    a) By performing all tasks themselves  
    b) By using standardized templates  
    c) By coordinating various project components and stakeholders  
    d) By avoiding risk management  
    Answer: c) By coordinating various project components and stakeholders  
    Explanation: Addressing complexity involves ensuring that all project components and stakeholders are well-coordinated and aligned.

39. What is the benefit of a project management information system (PMIS) in managing complexity?
    a) It reduces project costs  
    b) It simplifies project scope  
    c) It provides tools for managing and integrating project information  
    d) It eliminates project risks  
    Answer: c) It provides tools for managing and integrating project information  
    Explanation: A PMIS offers tools and techniques for efficiently managing project data and integrating various project elements.

40. Which of the following is a key challenge in managing integration in public and nonprofit projects?
    a) Simple project scope  
    b) Limited stakeholder involvement  
    c) Coordinating multiple interdependent tasks and ensuring their alignment  
    d) Standardized procedures  
    Answer: c) Coordinating multiple interdependent tasks and ensuring their alignment  
    Explanation: The main challenge in integration management is ensuring that various interdependent tasks are well-coordinated and aligned to achieve project objectives.

    41. How can a project manager effectively manage stakeholder expectations?
    a) By excluding stakeholders from decision-making  
    b) By aligning project goals with stakeholder needs and maintaining clear communication  
    c) By focusing only on the project scope  
    d) By reducing project costs  
    Answer: b) By aligning project goals with stakeholder needs and maintaining clear communication  
    Explanation: Effective management of stakeholder expectations involves understanding their needs, aligning them with project goals, and maintaining open communication.

42. Which factor can lead to increased project integration complexity?
    a) Simple project tasks  
    b) High level of standardization  
    c) Changes in project scope  
    d) Limited stakeholder involvement  
    Answer: c) Changes in project scope  
    Explanation: Scope changes can increase complexity by requiring adjustments to various integrated project components.


43. What is the purpose of contract administration in public and nonprofit projects?
    a) To reduce project scope  
    b) To ensure that contract terms are met and manage changes to the contract  
    c) To evaluate project risks  
    d) To schedule project tasks  
    Answer: b) To ensure that contract terms are met and manage changes to the contract  
    Explanation: Contract administration ensures that the terms of the contract are properly executed and managed throughout the project.

44. What is the primary purpose of a procurement plan in public and nonprofit projects?
    a) To reduce project costs  
    b) To outline how project procurements will be planned, conducted, and controlled  
    c) To eliminate project risks  
    d) To define project scope  
    Answer: b) To outline how project procurements will be planned, conducted, and controlled  
    Explanation: A procurement plan details the strategy for acquiring necessary resources and services, ensuring that procurement activities are managed effectively.

45. What is the role of change management in integration?
    a) It defines the project scope  
    b) It ensures changes are systematically managed and integrated  
    c) It schedules project tasks  
    d) It estimates project costs  
    Answer: b) It ensures changes are systematically managed and integrated  
    Explanation: Change management ensures that changes are evaluated, approved, and integrated into the project without disrupting overall progress.

46. What is a performance report in the context of project integration?
    a) A document outlining the project’s scope  
    b) A detailed plan for risk management  
    c) A report that provides information on project progress and performance  
    d) A list of project stakeholders  
    Answer: c) A report that provides information on project progress and performance  
    Explanation: Performance reports keep stakeholders informed about the project’s progress, performance, and any issues that may arise.

47. Which document is typically used to initiate a change request in public and nonprofit projects?
    a) Project Charter  
    b) Change Request Form  
    c) Risk Management Plan  
    d) Quality Control Plan  
    Answer: b) Change Request Form  
    Explanation: A Change Request Form is used to formally propose changes to the project scope, schedule, budget, or other aspects.

48. What is the primary purpose of a project status report?
    a) To define project scope  
    b) To provide updates on project progress to stakeholders  
    c) To schedule project tasks  
    d) To evaluate project risks  
    Answer: b) To provide updates on project progress to stakeholders  
    Explanation: A project status report keeps stakeholders informed about the current state of the project, including progress, issues, and upcoming tasks.

    49. What is the benefit of using earned value management (EVM) in public and nonprofit projects?
    a) It simplifies project tasks  
    b) It provides a comprehensive view of project performance by integrating scope, schedule, and cost  
    c) It eliminates project risks  
    d) It reduces project scope  
    Answer: b) It provides a comprehensive view of project performance by integrating scope, schedule, and cost  
    Explanation: Earned Value Management (EVM) integrates project scope, schedule, and cost to provide a detailed view of project performance and progress.

50. What is the primary function of a project integration management plan?
    a) To define project scope  
    b) To describe how project integration will be planned, executed, and controlled  
    c) To evaluate project risks  
    d) To schedule project tasks  
    Answer: b) To describe how project integration will be planned, executed, and controlled  
    Explanation: A project integration management plan outlines the processes and activities required to ensure all project components are effectively coordinated and integrated.

51. Which tool helps in tracking the completion of project tasks and milestones?
    a) Fishbone Diagram  
    b) SWOT Analysis  
    c) Gantt Chart  
    d) Risk Register  
    Answer: c) Gantt Chart  
    Explanation: A Gantt Chart is a visual tool that helps in tracking the completion of tasks and milestones, showing their dependencies and timelines.

52. What is the role of communication management in public and nonprofit project integration?
    a) To reduce project costs  
    b) To ensure all project stakeholders are informed and engaged  
    c) To simplify project tasks  
    d) To eliminate project risks  
    Answer: b) To ensure all project stakeholders are informed and engaged  
    Explanation: Effective communication management ensures that all stakeholders are kept informed and engaged, which is essential for successful project integration.

53. What is the significance of project performance monitoring?
    a) It defines project scope  
    b) It helps track and measure project progress and performance  
    c) It schedules project tasks  
    d) It reduces project complexity  
    Answer: b) It helps track and measure project progress and performance  
    Explanation: Monitoring project performance allows the project manager to track progress, identify issues, and take corrective actions to keep the project on track.

54. How does stakeholder analysis contribute to integration management?
    a) By ignoring stakeholder inputs  
    b) By identifying and managing stakeholder needs and expectations  
    c) By reducing project complexity  
    d) By eliminating project risks  
    Answer: b) By identifying and managing stakeholder needs and expectations  
    Explanation: Stakeholder analysis helps in understanding and managing stakeholder needs and expectations, which is crucial for integrating various project elements effectively.

55. What is a risk register?
    a) A document that lists potential project risks and their management strategies  
    b) A list of project stakeholders  
    c) A project schedule  
    d) A quality control tool  
    Answer: a) A document that lists potential project risks and their management strategies  
    Explanation: A risk register is used to identify, assess, and manage potential risks throughout the project lifecycle.

56. What is a key benefit of having a well-defined project scope?
    a) It increases project costs  
    b) It reduces the need for stakeholder involvement  
    c) It helps manage project changes and complexity more effectively  
    d) It eliminates project risks  
    Answer: c) It helps manage project changes and complexity more effectively  
    Explanation: A well-defined project scope provides clear boundaries and expectations, making it easier to manage changes and complexity.

    57. Which tool is used to display the project schedule and track progress?
    a) PERT Chart  
    b) Fishbone Diagram  
    c) Gantt Chart  
    d) SWOT Analysis  
    Answer: c) Gantt Chart  
    Explanation: A Gantt Chart visually represents the project schedule, showing tasks, durations, and dependencies, and is used to track progress.

58. How does stakeholder engagement contribute to successful project integration?
    a) By excluding stakeholders from decision-making  
    b) By ensuring stakeholders are informed and their needs are considered  
    c) By simplifying project tasks  
    d) By reducing project scope  
    Answer: b) By ensuring stakeholders are informed and their needs are considered  
    Explanation: Engaging stakeholders ensures their expectations and requirements are addressed, leading to better project outcomes and smoother integration of project elements.

59. What is the primary challenge in managing public and nonprofit projects?
    a) Limited scope  
    b) Simple stakeholder requirements  
    c) High degree of interdependencies and coordination required  
    d) Standardized procedures  
    Answer: c) High degree of interdependencies and coordination required  
    Explanation: Public and nonprofit projects often involve complex interdependencies and require extensive coordination among various stakeholders and tasks.

60. What is the purpose of a project closure report?
    a) To initiate the project  
    b) To summarize project performance and formally close the project  
    c) To schedule project tasks  
    d) To manage project risks  
    Answer: b) To summarize project performance and formally close the project  
    Explanation: A project closure report documents the project’s outcomes, lessons learned, and formally closes the project.

-//-/
Predictive analysis and Data Science

Sure, here are the remaining questions to complete the set of 60:

43. What is the purpose of contract administration in public and nonprofit projects?
    a) To reduce project scope  
    b) To ensure that contract terms are met and manage changes to the contract  
    c) To evaluate project risks  
    d) To schedule project tasks  
    Answer: b) To ensure that contract terms are met and manage changes to the contract  
    Explanation: Contract administration ensures that the terms of the contract are properly executed and managed throughout the project.

44. What is the primary purpose of a procurement plan in public and nonprofit projects?
    a) To reduce project costs  
    b) To outline how project procurements will be planned, conducted, and controlled  
    c) To eliminate project risks  
    d) To define project scope  
    Answer: b) To outline how project procurements will be planned, conducted, and controlled  
    Explanation: A procurement plan details the strategy for acquiring necessary resources and services, ensuring that procurement activities are managed effectively.

45. What is the role of change management in integration?
    a) It defines the project scope  
    b) It ensures changes are systematically managed and integrated  
    c) It schedules project tasks  
    d) It estimates project costs  
    Answer: b) It ensures changes are systematically managed and integrated  
    Explanation: Change management ensures that changes are evaluated, approved, and integrated into the project without disrupting overall progress.

46. What is a performance report in the context of project integration?
    a) A document outlining the project’s scope  
    b) A detailed plan for risk management  
    c) A report that provides information on project progress and performance  
    d) A list of project stakeholders  
    Answer: c) A report that provides information on project progress and performance  
    Explanation: Performance reports keep stakeholders informed about the project’s progress, performance, and any issues that may arise.

47. Which document is typically used to initiate a change request in public and nonprofit projects?
    a) Project Charter  
    b) Change Request Form  
    c) Risk Management Plan  
    d) Quality Control Plan  
    Answer: b) Change Request Form  
    Explanation: A Change Request Form is used to formally propose changes to the project scope, schedule, budget, or other aspects.

48. What is the primary purpose of a project status report?
    a) To define project scope  
    b) To provide updates on project progress to stakeholders  
    c) To schedule project tasks  
    d) To evaluate project risks  
    Answer: b) To provide updates on project progress to stakeholders  
    Explanation: A project status report keeps stakeholders informed about the current state of the project, including progress, issues, and upcoming tasks.

49. What is the benefit of using earned value management (EVM) in public and nonprofit projects?
    a) It simplifies project tasks  
    b) It provides a comprehensive view of project performance by integrating scope, schedule, and cost  
    c) It eliminates project risks  
    d) It reduces project scope  
    Answer: b) It provides a comprehensive view of project performance by integrating scope, schedule, and cost  
    Explanation: Earned Value Management (EVM) integrates project scope, schedule, and cost to provide a detailed view of project performance and progress.

50. What is the primary function of a project integration management plan?
    a) To define project scope  
    b) To describe how project integration will be planned, executed, and controlled  
    c) To evaluate project risks  
    d) To schedule project tasks  
    Answer: b) To describe how project integration will be planned, executed, and controlled  
    Explanation: A project integration management plan outlines the processes and activities required to ensure all project components are effectively coordinated and integrated.

51. Which tool helps in tracking the completion of project tasks and milestones?
    a) Fishbone Diagram  
    b) SWOT Analysis  
    c) Gantt Chart  
    d) Risk Register  
    Answer: c) Gantt Chart  
    Explanation: A Gantt Chart is a visual tool that helps in tracking the completion of tasks and milestones, showing their dependencies and timelines.

52. What is the role of communication management in public and nonprofit project integration?
    a) To reduce project costs  
    b) To ensure all project stakeholders are informed and engaged  
    c) To simplify project tasks  
    d) To eliminate project risks  
    Answer: b) To ensure all project stakeholders are informed and engaged  
    Explanation: Effective communication management ensures that all stakeholders are kept informed and engaged, which is essential for successful project integration.

53. What is the significance of project performance monitoring?
    a) It defines project scope  
    b) It helps track and measure project progress and performance  
    c) It schedules project tasks  
    d) It reduces project complexity  
    Answer: b) It helps track and measure project progress and performance  
    Explanation: Monitoring project performance allows the project manager to track progress, identify issues, and take corrective actions to keep the project on track.

54. How does stakeholder analysis contribute to integration management?
    a) By ignoring stakeholder inputs  
    b) By identifying and managing stakeholder needs and expectations  
    c) By reducing project complexity  
    d) By eliminating project risks  
    Answer: b) By identifying and managing stakeholder needs and expectations  
    Explanation: Stakeholder analysis helps in understanding and managing stakeholder needs and expectations, which is crucial for integrating various project elements effectively.

    55. What is a risk register?
    a) A document that lists potential project risks and their management strategies  
    b) A list of project stakeholders  
    c) A project schedule  
    d) A quality control tool  
    Answer: a) A document that lists potential project risks and their management strategies  
    Explanation: A risk register is used to identify, assess, and manage potential risks throughout the project lifecycle.

56. What is a key benefit of having a well-defined project scope?
    a) It increases project costs  
    b) It reduces the need for stakeholder involvement  
    c) It helps manage project changes and complexity more effectively  
    d) It eliminates project risks  
    Answer: c) It helps manage project changes and complexity more effectively  
    Explanation: A well-defined project scope provides clear boundaries and expectations, making it easier to manage changes and complexity.

57. Which tool is used to display the project schedule and track progress?
    a) PERT Chart  
    b) Fishbone Diagram  
    c) Gantt Chart  
    d) SWOT Analysis  
    Answer: c) Gantt Chart  
    Explanation: A Gantt Chart visually represents the project schedule, showing tasks, durations, and dependencies, and is used to track progress.

58. How does stakeholder engagement contribute to successful project integration?
    a) By excluding stakeholders from decision-making  
    b) By ensuring stakeholders are informed and their needs are considered  
    c) By simplifying project tasks  
    d) By reducing project scope  
    Answer: b) By ensuring stakeholders are informed and their needs are considered  
    Explanation: Engaging stakeholders ensures their expectations and requirements are addressed, leading to better project outcomes and smoother integration of project elements.

59. What is the primary challenge in managing public and nonprofit projects?
    a) Limited scope  
    b) Simple stakeholder requirements  
    c) High degree of interdependencies and coordination required  
    d) Standardized procedures  
    Answer: c) High degree of interdependencies and coordination required  
    Explanation: Public and nonprofit projects often involve complex interdependencies and require extensive coordination among various stakeholders and tasks.

60. What is the purpose of a project closure report?
    a) To initiate the project  
    b) To summarize project performance and formally close the project  
    c) To schedule project tasks  
    d) To manage project risks  
    Answer: b) To summarize project performance and formally close the project  
    Explanation: A project closure report documents the project’s outcomes, lessons learned, and formally closes the project.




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
#         question_text = lines[0].replace("", "").strip()

#         options = []
#         answer = None
#         explanation = None

#         for line in lines[1:]:
#             line = line.strip()
#             if line.startswith('**Answer:'):
#                 answer = line.replace('Answer:', '').strip()
#             elif line.startswith('Explanation:'):
#                 explanation = line.replace('Explanation:', '').strip()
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
        question_text = lines[0].replace("", "").strip()

        options = []
        answer = None
        explanation = None

        for line in lines[1:]:
            line = line.strip()
            if line.startswith('**Answer:'):
                answer = line.replace('Answer:', '').strip()
            elif line.startswith('Explanation:'):
                explanation = line.replace('Explanation:', '').strip()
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