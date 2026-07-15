This folder contains files related to work in Applied 7.


Question 1 (7.2):
(Start) → [Node 1: if purchase_count > 10]
  ├── (True) → [Node 2: loyal_customer = True] 
  │   └── (Next) → [Node 3: if cart_value >= 250]
  └── (False) → [Node 3: if cart_value >= 250]

[Node 3: if cart_value >= 250]
  ├── (True) → [Node 4: if seniors]
  └── (False) → [Node 6: elif cart_value >= 100]

[Node 4: if seniors]
  ├── (True) → [Node 5: discount = 15]
  └── (False) → [Node 7: discount = 10]

[Node 6: elif cart_value >= 100]
  ├── (True) → [Node 8: if seniors]
  └── (False) → [Node 10: discount = 5]

[Node 8: if seniors]
  ├── (True) → [Node 9: discount = 10]
  └── (False) → [Node 11: discount = 5]

[Node 11: if loyal_customer]
  ├── (True) → [Node 12: discount += 5]
  └── (False) → [Node 13: return discount]

[Node 13: return discount]


What I have learnt:

White Box Testing Techniques: The passage discusses white box testing techniques such as modified decision/condition coverage and path coverage, emphasizing their benefits and limitations.

Statement Coverage: It covers the concept of statement coverage, which ensures that every statement in the code is executed at least once during testing.

Branch/Decision Coverage: This technique ensures that every possible branch (or decision) in the code is tested, ensuring that each decision's true and false outcomes are covered.

Condition Coverage: Condition coverage looks at all individual conditions within a decision to ensure that each one is evaluated to both true and false.

Condition/Decision Coverage: This combines both condition and decision coverage, ensuring that all conditions and decisions within the code are tested.

Modified Condition/Decision Coverage (MC/DC): MC/DC is a more refined technique that reduces the number of test cases required by focusing on the independence of each condition within a decision. This technique ensures that each condition independently affects the decision's outcome.

MC/DC Test Case Reduction: While standard condition/decision coverage might require 2^n tests for n conditions, MC/DC reduces this to n+1 tests by identifying key independence pairs.

Finding Test Cases Using MC/DC: The passage provides an example using the expression (A and (B or C)) to illustrate how to derive test cases based on independence pairs, demonstrating how MC/DC simplifies the testing process while maintaining thorough coverage.
