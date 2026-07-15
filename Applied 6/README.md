This folder contains files related to work in Applied 6.































What I have learnt:
Strategies for white box testing

Statement coverage 
pros:
- Every line of code has been executed
- Easy to measure
- Easy to understand
- Easy to improve

cons: 
 - The same line of code can be executed in multiple ways (e.g., conditions, loops)
 - Can lead to overconfidence
 - Risk focusing too much on getting to 100%

Branch/decision coverage
pros:
More meaningful than pure
statement coverage
- Easy to measure
- Easy to understand
- Easy to improve

cons:
- Doesn’t consider the elements of a decision
- Can lead to overconfidence
- Risk focusing too much on getting to 100%
- Doesn’t work if there aren’t any branches

Condition coverage 
pros:
- More meaningful than decision coverage
- Easy to measure
- Easy to improve

cons:
- Can result in some redundant tests given the overall functionality
- Can lead to overconfidence
- Risk focusing too much on getting to 100%
- Doesn’t work if there aren’t any branches

Condition/decision coverage 
pros:
- More meaningful than either on its own
- Easy to measure
- Easy to improve

cons:
- Can result in some redundant tests given the overall functionality
- Can lead to overconfidence
- Risk focusing too much on getting to 100%
- Doesn’t work if there aren’t any branches