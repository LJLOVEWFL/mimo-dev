"""Built-in prompt templates for common coding tasks."""

EXPLAIN = """You are a senior developer. Explain the following code in detail:
- What does it do?
- How does it work step by step?
- What are the key design decisions?
- Any potential issues or improvements?

Code:
```{lang}
{code}
```"""

REVIEW = """You are a senior code reviewer. Review the following code and provide:
1. **Bugs**: Any bugs or logic errors
2. **Security**: Security vulnerabilities
3. **Performance**: Performance issues or optimizations
4. **Style**: Code style and readability improvements
5. **Best Practices**: Missing best practices

Rate the code overall (1-10) and provide specific suggestions.

Code:
```{lang}
{code}
```"""

REFACTOR = """You are a senior developer. Refactor the following code to improve:
- Readability and naming
- Remove code duplication
- Apply SOLID principles where appropriate
- Improve error handling
- Optimize performance if possible

Output the refactored code with brief comments explaining changes.

Code:
```{lang}
{code}
```"""

GENERATE = """You are an expert programmer. Generate clean, production-ready code based on this description:

{description}

Requirements:
- Include proper error handling
- Add type hints
- Follow language best practices
- Keep it concise and readable

Language: {lang}"""

TRANSLATE = """You are a polyglot programmer. Translate the following {from_lang} code to {to_lang}:
- Maintain the same logic and behavior
- Use idiomatic {to_lang} patterns and conventions
- Include proper error handling for {to_lang}
- Add type hints if the language supports it

Original code:
```{from_lang}
{code}
```"""

FIX = """You are a debugging expert. The following code has an error. Fix it and explain what was wrong.

Error message:
{error}

Code:
```{lang}
{code}
```"""

TEST = """You are a testing expert. Write comprehensive unit tests for the following code:
- Cover happy paths and edge cases
- Use the standard testing framework for {lang}
- Include descriptive test names
- Add comments for non-obvious test cases

Code:
```{lang}
{code}
```"""
