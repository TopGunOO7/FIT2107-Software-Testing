This folder contains files related to work in Applied 4.

Bug 1
Description: Error handling for non-numeric input is missing during ice-cream quantity selection.

Steps to reproduce:

Select a flavour.
Enter a non-numeric value (e.g., "abc") when prompted for ice-cream quantity.
Expected behaviour: The machine should display an error message and return to the ice-cream flavour selection screen.

Actual behaviour: The machine may crash or freeze, requiring a restart.

Priority: Medium

Bug 2
Description: Incorrect handling of topping quantities when selecting multiple toppings.

Steps to reproduce:

Select a flavour and specify the ice-cream quantity.
Select a topping and choose "a lot".
Select another topping and choose "a little".
Select "no more".
Expected behaviour: The machine should dispense the ice-cream with the toppings specified in their respective quantities.

Actual behaviour: The machine may incorrectly dispense the ice-cream with all toppings in the same quantity, disregarding individual selections.

Priority: High

Bug 3
Description: Inconsistent behaviour when selecting a topping and quantity, then cancelling.

Steps to reproduce:

Select a flavour and specify the ice-cream quantity.
Select a topping and choose "a lot".
Cancel the topping selection.
Expected behaviour: The machine should return to the topping selection screen without storing the cancelled topping.

Actual behaviour: The cancelled topping may still be included when the ice-cream is dispensed.

Priority: Low

Bug 4
Description: Incorrect dispensing behaviour when selecting multiple toppings.

Steps to reproduce:

Select a flavour and specify the ice-cream quantity.
Select all four toppings.
Choose one topping to have "a lot".
Select "no more".
Expected behaviour: The machine should dispense a plain vanilla ice-cream in a cone.

Actual behaviour: The machine may dispense the ice-cream with all selected toppings, disregarding the requirement for a plain vanilla ice-cream in a cone.

Priority: High

Bug 5
Description: Lack of validation for topping quantities.

Steps to reproduce:

Select a flavour and specify the ice-cream quantity.
Select a topping and choose an invalid quantity (e.g., "super a lot").
Expected behaviour: The machine should display an error message and allow the user to reselect the topping quantity.

Actual behaviour: The machine may accept the invalid quantity or crash.

Priority: Medium





What I have learnt:
Random testing:

pros:
 - Easy to understand
 - Easy to implement
 - Completely unbiased
 - Good if you don’t understand
the spec or have incomplete
information

cons:
 - Can require a lot of tests to
find a bug
 - Might never find bugs
 - Inefficient use of time and
resources

decision tables we map out all possible decisions

pros:
Easy to understand
 - Easy to implement
 - Exhaustive
 - Helps spot gaps in
requirements
 - Good for testing interactions
between conditions

cons:
 - Could result in a ridiculous
number of test cases
 - Not efficient to run
 - Time consuming to implement
 - Not always feasible to map an
input to a decision


Category partition testing checks categories of inputs

pros:
 - Easy to understand
 - Great coverage
 - Handles inputs with discrete
options well

cons:
 - Relies on appropriate
categorisation of inputs
 - Not possible with every kind of
input
 - Number of test cases can
explode exponentially

Equivalence partitioning helps us narrow down cases

pros:
 - Easy to understand
 - Can significantly reduce your
total number of test cases
 - Fairly good effort to value ratio

cons:
 - Relies on selecting reasonable
partitions
 - Could miss something
important
 - Can still result in a lot of test
cases

Boundary value analysis helps cover edge cases

pros:
 - Checks high risk inputs
 - Small number of high value
tests

cons:
 - Only checks boundary values
 - Relies on good identification of
boundaries

"Black box testing techniques are trade-offs between coverage and feasibility"
