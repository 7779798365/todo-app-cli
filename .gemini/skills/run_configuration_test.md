# Skill: Run Configuration Test

**Assigned Agent:** QA Agent

## 1. Purpose

This skill executes a single, targeted test case against an LLM using a specific configuration. It is designed to quickly validate the behavior of a model with certain parameters (e.g., model name, temperature, provider) for the "Todo App" project.

## 2. Usage Scenarios

- **A/B Testing Prompts:** Run the same configuration with different prompts to see which performs better.
- **Validating Model Providers:** Run the same prompt and parameters against different model providers (e.g., Gemini, OpenRouter) to compare outputs.
- **Regression Testing:** As part of a test suite, run a set of configuration tests to ensure that model behavior remains consistent after changes.

## 3. Required Inputs

- `test_name` (string): A unique identifier for the test.
- `llm_config` (JSON object): The specific model configuration to use for the test.
- `prompt` (string): The input prompt to send to the model.
- `assertion` (JSON object): The criteria for a successful test run.

**Example Input:**
```json
{
  "test_name": "todo_creation_high_priority",
  "llm_config": {
    "model_name": "gemini-1.5-flash",
    "temperature": 0.0,
    "provider": "google"
  },
  "prompt": "Create a high-priority task to 'review the spec'.",
  "assertion": {
    "type": "contains",
    "value": "\"priority\": \"high\""
  }
}
```

## 4. Execution Flow

1.  **Receive Inputs:** The agent receives the `test_name`, `llm_config`, `prompt`, and `assertion`.
2.  **Instantiate Client:** The agent initializes an LLM client using the parameters specified in `llm_config`. If a `provider` is specified, it uses the appropriate client for that provider.
3.  **Execute Call:** The agent sends the `prompt` to the configured LLM and awaits the response.
4.  **Run Assertion:**
    - The agent checks the `assertion.type`.
    - If `type` is `contains`, it verifies that the `assertion.value` is a substring of the LLM's response text.
    - If `type` is `not_contains`, it verifies that the `assertion.value` is **not** a substring of the response.
    - If `type` is `is_json`, it verifies the response is a valid JSON object.
5.  **Generate Report:** The agent produces a report with the test result, the model's full response, and any errors.

## 5. Expected Output

A JSON object summarizing the test outcome.

- **On Pass:**
  ```json
  {
    "test_name": "todo_creation_high_priority",
    "status": "passed",
    "message": "Assertion 'contains' passed.",
    "llm_response": "{\"action\": \"create_task\", \"details\": {\"title\": \"review the spec\", \"priority\": \"high\"}}"
  }
  ```
- **On Fail:**
  ```json
  {
    "test_name": "todo_creation_high_priority",
    "status": "failed",
    "message": "Assertion 'contains' failed. Expected '\"priority\": \"high\"' to be in the response.",
    "llm_response": "{\"action\": \"create_task\", \"details\": {\"title\": \"review the spec\", \"priority\": \"medium\"}}"
  }
  ```

## 6. Error Handling

- **Configuration Error:** If the `llm_config` contains invalid parameters (e.g., a non-existent model name), the skill returns a `failed` status with a descriptive error message.
- **API Error:** If the call to the LLM API fails (e.g., due to network issues, authentication failure, or rate limiting), the skill returns a `failed` status and includes the error details from the API.
- **Invalid Assertion:** If the `assertion.type` is unsupported, the skill returns a `failed` status with a message indicating the invalid assertion type.
