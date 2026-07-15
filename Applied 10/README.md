This folder contains files related to work in Applied 10.

For Q8, the code smells are (there could be more):
1. Magic numbers
2. Deeply nested conditionals
3. Unnecessary ‘== True’ checks in conditions
4. Poor naming
5. Repetitive code in main
6. No comments
7. No error handling
8. Not using python standard ‘if __name__ == ‘__main__’’ for the main code












What I have learnt:

There are several ways code can be poor quality:
 - Buggy
 - Slow
 - Hard to read or understand
 - Inconsistent structure or use of conventions
 - Poor or no documentation
 - Resource intensive
 - Hard to extend
 - Poor file structure
 - Long methods

There are many consequences of poor code quality:
 - More bugs
 - Increased development time
 - Harder to onboard new developers
 - Slower performance
 - Harder to reuse code in other projects
 - Harder to test
 - Harder to measure performance
 - Unhappy customers
 - Harder to measure progress
 - Unexpected roadblocks

Code conventions:
 - casing:
 	- snake_case 
 	- PascalCase
	- kebab-case 
 	- camelCase
 - bracket placement
 - operator spacing

Static analysis tools help identify potential issues
 - Software metrics:
	 - Metrics help us make decisions
	 - Metrics help with one or more tasks/goals

The metrics you use depend on your goals:
 - What 
 - Why 
 - How

Complexity metrics can indicate quality:
 - Lines of code is an easy and understandable metric
 - Cyclomatic complexity identifies problem areas
 - Halstead complexity measures difficulty

Test coverage is easy and understandable:
Total coverage = (covered_statements + covered_branches) / (total_statements + total_branches)

Test efficiency measures how resources were used:
Test efficiency = Number of defects found in unit testing / Number of defects found in unit+user testing

Test efficiency measures how resources were used:
Defect density = Number of bugs / Number of <X>

Mutation testing measures test quality
Mutation score = Number of mutants found / Total number of mutants

+Quality can be measured on high and low levels, and everything can be measured






