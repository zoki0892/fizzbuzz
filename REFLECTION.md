# Reflection on TDD and FizzBuzz

## 1. Intentional Programming

Writing the test first forced me to think clearly about the function’s input and output before touching the implementation.  
By starting with `fizzbuzz(1) -> "1"`, I had to decide that the function would take an integer and always return a string.  
This made the interface very explicit and simple, and it stopped me from adding extra parameters or features that weren’t needed yet.  
In other words, the test captured my intent, and the code had to follow that intent instead of the other way around.

## 2. Tests as executable documentation

The unit tests ended up describing the behavior of the function in a very concrete way.  
Anyone reading the tests can see examples like `fizzbuzz(3) == "Fizz"` and `fizzbuzz(15) == "FizzBuzz"` without reading any comments.  
Because the tests actually run, they are “compileable and executable documentation”: if I break the behavior, the tests fail and tell me exactly what rule I violated.  
This is more reliable than separate written documentation, which can easily become outdated.

## 3. Confidence to refactor and responding to change

Once I had a full suite of passing tests, I felt much more confident about refactoring the `fizzbuzz` function.  
I could change the internal structure (for example, switching from multiple `if` statements to building up a `result` string) and quickly check that I hadn’t changed the external behavior.  
This safety net supports the Agile value of “responding to change over following a plan” because I can adapt the design as new requirements appear, knowing the tests will catch regressions.  
Instead of being afraid to touch working code, the tests encouraged me to improve it continuously.
