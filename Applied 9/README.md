This folder contains files related to work in Applied 9.

DISCLAMER! "THERE IS NO APPLIED TASKS THIS WEEK"



What I have learnt:

CI/CD enables automated integration and delivery (The word continuous is key!)

CI/CD activities are triggered 
 - { If X -> then Y }
 - { If condition -> then action }

CI/CD runs in a pipeline with a number of stages
  + For CI
 	- Build
 	- Unit tests
 	- Integrated tests
 + For CD
	- Review
	- Staging
	- Production

Why use a CI pipeline?
 - Find issues quickly and early
 - Remove manual testing processes
 - Can’t forget to run all the tests
 - Less risk of release day crunch
 - Integrates testing into the development process
 - New code gets distributed to the development team quickly 󰳕󰠁
 - CI is a scalable process
 - Reduced risk of merge conflicts

Static analysis checks code without running it.

Why use static analysis?
 - Check for consistency with language conventions
 - Find code smells
 - Catch issues that might become bugs
 - Find security problems
 - Find documentation gaps
 - Find maintenance issues 


Pylint is a static code analyser for Python 2 or 3. The latest version supports Python 3.8.0 and above.
Pylint analyses your code without actually running it. It checks for errors, enforces a coding standard,
looks for code smells, and can make suggestions about how the code could be refactored.

Pylint checks for bugs and code smells.
Pycodestyle checks your coding style
CPD finds duplicated code
Pydocstyle checks documentation style

Technical debt:
 - Technical debt often comes from taking shortcuts
 - Technical debt also comes from time (new version)

What are the specific causes of technical debt?
 - Long-running project
 - Poor requirements gathering
 - Changing requirements
 - Bad processes
 - Poor testing
 - High developer turnover
 - Poor documentation
 - Poor collaboration
 - Bad technical leadership
 - Tight deadlines
 - Lack of development standards
 - Inexperience
 - Poor choice of development tools
 - Bad technical stack
 - Overcomplicated design
 - Unrealistic productivity goals
 - Forgetting to fix temporary workarounds
 - Lack of planning ahead
 - Misunderstood requirements

Red flags for technical debt
 - Slow progress
 - Large backlogs
 - More bugs, but possibly fewer bug reports
 - Fewer deployments
 - Tests are getting harder to write
 - Programmers are sad
 - Hard to induct new developers
 - “Don’t touch X”
 - “We’ll be stuffed if <person> leaves, they’re the only one who can <Y>”

We can categorise technical debt into four types:
 - Code
 - Tests
 - Documentation
 - Defect


