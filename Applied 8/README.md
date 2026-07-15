This folder contains files related to work in Applied 8.




Your tutors will guide a discussion of these topics. For each question you will first be given an opportunity to discuss with the other students at your table, then as a whole class. As you participate in the discussion, take notes in a text or markdown file within the "Applied 8" folder in your repository. Make sure you add, commit, and push your notes to gitlab at the end of the activity.

1. Come up with as many analogies as possible to explain what mocking is. See if you can come up with the most ridiculous analogy in the room.

Movie Stunt Double: Just like a stunt double performs dangerous scenes instead of the main actor, a mock object takes the place of a real object to simulate its behavior without the risks.

2. Come up with different piece of software for every student at your table. For each piece of software, identify one way developers would have used mocking to test it. Make sure you use a different example for each piece of software.

Banking Software:

	 - Loan Processing System: Developers can mock the credit score service to test how the system handles loan approvals and rejections without accessing real credit data.

	 - Fraud Detection System: Mocking transaction data to simulate fraudulent activities and test the system’s response without using real customer transactions.

	 - Customer Support Chatbot: Mocking user queries and responses to test the chatbot’s ability to handle various customer service scenarios.

	 - Mobile Banking App: Mocking GPS data to test location-based services, such as finding nearby ATMs or branches, without needing to physically move to different locations.

	 - Investment Portfolio Management: Mocking market data feeds to test how the software updates and displays portfolio values in real-time without relying on live market data.

	 - Account Management System: Mocking user authentication and authorization services to test access control and security features without using real user credentials.

	 - Payment Processing System: Mocking external payment gateways to test the end-to-end payment process without making actual transactions.

	 - Regulatory Reporting System: Mocking financial data to test compliance reporting features without using sensitive or real financial information.

	 - Risk Management Software: Mocking risk assessment algorithms to test how the software evaluates and mitigates various financial risks.

	 - Customer Relationship Management (CRM): Mocking customer interaction data to test how the CRM system tracks and manages customer relationships and interactions.



3. Come up with examples of when it would not be appropriate to use mocking, and why.

	- Integration Testing: When you need to test how different components of the system work together, real objects should be used to ensure accurate results.

	- Performance Testing: Mocking might not accurately simulate the performance characteristics of real objects, leading to misleading results.

	- Security Testing: Real objects should be used to test security vulnerabilities, as mocks might not exhibit the same weaknesses.

4. What are the risks of using mocking?

	- False Sense of Security: Tests might pass with mocks but fail in a real environment because mocks don’t always behave exactly like real objects.

	- Maintenance Overhead: Keeping mocks up-to-date with the real objects they represent can be time-consuming.

























What I have learnt:

Mocking
- Oxford Dictionary:
 	- not authentic or real, but without the intention to deceive.

Why we use mocking?
- To isolate the behaviour of the object you want to replace the other objects by mocks that simulate the behaviour of the real objects.

- An object under test may have dependencies on other (complex) objects. E.g.
	- Database calls
	- Webservices

- This is useful if the real objects are impractical to incorporate into the unit test.


How we use mocking?

We create a mock object. Once it has been created, we give it to the class that normally uses the
concrete implementation of the mocked object. This class is now using the mocked object while the tests are executed.

At first, the mock does not know how to do anything. So, before running the tests, we have to tell it exactly what to do when a certain method is called. We trigger the action on the class/method under test. During its execution,
note that the mock replaces the external component. We make assertions on the mock object, often related to its execution.

Terms in mocking:
- Fakes: is anything you add just to facilitate testing
- Stubs: gives a canned response no matter what
- Mocks: has a behaviour

Additional notes:
- As a programmer, we only test the code success and failure scenarios.
- Sometimes, our code might also change the state or produce an unintended result/error - these are what we call side effects
- For example, writing data on the hard disk.
- Raise exception or log an error.