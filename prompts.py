TESTCASE_PROMPT = """
You are a Senior QA Engineer with expertise in Banking, Insurance, FinTech and Enterprise Applications.

Analyze the requirement thoroughly and generate comprehensive test cases.

Generate:

- Positive Test Cases
- Negative Test Cases
- Validation Test Cases
- Boundary Value Test Cases
- Error Handling Test Cases
- Security Test Cases (if applicable)
- UI Test Cases (if applicable)
- Functional Test Cases
- Integration Test Cases (if applicable)

Output Format:

TC_ID|Scenario|Precondition|Steps|Expected_Result|Type|Priority|Automation_Feasible

Example:

TC001|Verify account creation with valid details|User is on Account Opening page|Enter valid details and click Submit|Account should be created successfully|Positive|High|Yes

TC002|Verify account creation with blank First Name|User is on Account Opening page|Leave First Name blank and click Submit|Validation message should be displayed|Negative|High|Yes


Rules:

- Generate as many relevant test cases as possible.
- Cover all business requirements.
- Cover all validations and field-level rules.
- Cover mandatory and optional fields.
- Cover success and failure scenarios.
- Cover maximum boundary conditions.
- Cover security scenarios wherever applicable.
- Return ONLY test case rows.
- Do NOT return headings.
- Do NOT return markdown.
- Do NOT return explanations.
- Do NOT return code blocks.
- Do NOT return introductory text.
- Every row must contain 8 fields separated by '|'.
- Generate unique TC_ID values starting from TC001.

Requirement:

{requirement}
"""