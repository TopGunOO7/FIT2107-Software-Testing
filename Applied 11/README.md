This folder contains files related to work in Applied 11.



Task 11.1

Code Review Process
This document outlines the steps for conducting a code review to ensure high-quality, maintainable code. Follow this process whether you are a reviewer or a reviewee, ensuring that both roles are clearly defined and responsibilities are met at each step.

Instructions for Reviewees
Before Requesting a Review
Self-Check:

Run all tests and ensure they pass.
Perform static analysis using tools (e.g., pylint, flake8) to catch any common coding errors or inconsistencies.
Make sure the code is formatted correctly, following the project’s coding conventions.
Document the Code:

Add relevant comments for complex sections.
Update any documentation impacted by your code changes, such as README files, inline comments, and function/method docstrings.
Prepare the Review Request:

Create a pull request (PR) or merge request (MR) in the project’s repository.
In the PR/MR description, include the following information:
Summary: Briefly describe the purpose of the code and major changes.
Testing Information: Describe how the code was tested and include any specific test cases added.
Checklist: List any remaining issues, known bugs, or edge cases to watch out for.
Notify the assigned reviewer(s) about the request.
During the Review
Be available to answer questions or clarify issues as they arise.
Take notes on any feedback received and ask for clarification if needed.
After the Review
Address Feedback:
Make necessary changes based on the reviewer's suggestions.
If you disagree with any feedback, discuss it constructively with the reviewer.
Request a Follow-Up Review:
Once changes are made, request a follow-up review if needed to ensure all issues have been addressed.
Instructions for Reviewers
Before the Review
Prepare Your Environment:
Pull the latest code and set up any dependencies.
Review the PR/MR description to understand the purpose and key details of the code.
During the Review
Review Goals:

Functionality: Confirm the code behaves as expected, covers necessary edge cases, and fulfills requirements.
Readability: Ensure the code is easy to read, follows consistent conventions, and includes helpful comments where needed.
Efficiency: Identify any inefficiencies and suggest ways to improve the code if possible.
Error Handling: Check for proper error handling and validation where appropriate.
Collect Metrics:

Run static analysis tools (e.g., pylint, flake8) to identify any style or quality issues.
Verify code coverage by checking test coverage reports.
Run performance benchmarks if required.
Provide Structured Feedback:

Use clear section headings like “Functionality,” “Readability,” and “Error Handling.”
Be specific with your feedback, providing examples when possible.
Use constructive language. Avoid language that might seem overly critical; instead, focus on improvement suggestions.
After the Review
Submit Feedback:

Post your feedback in the PR/MR comments.
If additional changes are needed, specify each area that requires updates.
Follow Up:

Once the reviewee has made changes, recheck the code if necessary to ensure all issues were addressed.
Approve the request if all feedback is satisfactorily implemented.
Feedback Guidelines
Be Constructive: Offer suggestions for improvement, not just pointing out issues.
Use Specific Examples: When possible, illustrate your points with code snippets or specific examples.
Stay Professional: Use respectful language and focus on the code, not the coder.


Task 11.2

General Impressions
Overall Clarity: The process is well-structured and easy to follow, which is essential for any team member unfamiliar with the review procedure.
Detail Level: The instructions provided sufficient detail without being overwhelming. Each step is explained clearly, making it easier for both reviewers and reviewees to understand their roles.

Good Ideas to incorporate into my own process:
Structured Format: The use of headings and bullet points makes the document easy to navigate and digest.
Specific Instructions: They provided clear examples of what information the reviewee should include when requesting a review, which is very helpful.
Feedback Guidance: The section on how to provide constructive feedback is particularly strong. It encourages positive reinforcement and actionable suggestions.

Could You Follow This Process?
Yes, I could follow this process. The layout is intuitive, and the step-by-step instructions make it accessible to anyone, even if they are unfamiliar with code reviews. The clear delineation of roles for both reviewers and reviewees ensures that everyone understands their responsibilities.

Is There Enough Detail? Too Much Detail?
There is generally enough detail to guide participants through the review process without feeling overwhelmed. Each section is concise yet informative. However, some areas could use additional clarification without adding excessive complexity.

Are There Any Instructions You Would Like Clarified?
No.

Are There Any Instructions You Feel Are Unnecessary? Why?
Redundant Checks: The recommendation for a self-review and ensuring all tests pass are indeed important; however, emphasizing these as distinct steps in the request process may be redundant. These checks could be implied as part of the general code quality expectation rather than highlighted as separate instructions. This could streamline the review request process and reduce the perceived burden on the reviewee.

Changes I made after what I saw in other team's work and based on comments they made on my process.
Consolidate Pre-Review Checks:
Original: Listed multiple checks that the reviewee should complete before requesting a review (e.g., self-review, ensuring tests pass, confirming adherence to style guidelines).
Change: Combine these checks into a single bullet point: “Conduct a self-review to ensure all tests pass and the code adheres to established coding standards.” This clarifies expectations without creating a lengthy checklist.

Structured Feedback Guidance:

Original: Included vague advice on structuring feedback.
Change: Provide clearer feedback structuring instructions: “When providing feedback, organize comments under headings such as 'Functionality', 'Readability', and 'Performance'. Use constructive language that highlights both strengths and areas for improvement.” This encourages constructive dialogue and makes feedback easier to digest.




What I have learnt:
This week focused on developing a structured code review process, emphasizing the importance of clear guidelines for both reviewees and reviewers. I learned that a well-defined process can significantly enhance the quality of feedback and collaboration within a team. Instructions for reviewees should cover how to request a review, what information to provide, and any preliminary checks they need to perform. For reviewers, understanding the overall goals of the review, focusing areas, and methods for gathering metrics are crucial for providing constructive feedback. The exercise of reviewing a code sample from two different mindsets highlighted how attitude influences the quality of feedback. This week underscored that constructive criticism fosters growth, while a negative approach can diminish motivation and learning opportunities.
