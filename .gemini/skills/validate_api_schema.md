# Skill: Validate API Schema

**Assigned Agent:** QA Agent

## 1. Purpose

This skill verifies that a given tool schema (e.g., OpenAPI, JSON Schema) is compatible with the specific requirements of the Gemini API for function calling. It ensures that data types, formats, and structures will be correctly interpreted by the model.

## 2. Usage Scenarios

- **Before deploying new tools:** Run this skill during a CI/CD pipeline to prevent deployment of incompatible tool schemas.
- **During development:** Use this skill to get immediate feedback on a new or modified schema.
- **For debugging:** When a function call fails unexpectedly, use this skill to rule out schema incompatibility as the root cause.

## 3. Required Inputs

- `schema`: A JSON object representing the tool schema.

**Example Input:**
```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather in a given location",
    "parameters": {
      "type": "object",
      "properties": {
        "location": {
          "type": "string",
          "description": "The city and state, e.g. San Francisco, CA"
        },
        "unit": {
          "type": "string",
          "enum": ["celsius", "fahrenheit"]
        }
      },
      "required": ["location"]
    }
  }
}
```

## 4. Execution Flow

1.  **Receive Schema:** The agent receives the `schema` as a JSON object.
2.  **Format Sanitization:**
    - The agent recursively traverses the schema.
    - It identifies properties with a `format` field (e.g., `int32`, `int64`, `float`, `double`).
    - It removes these `format` fields, as they are not supported by the Gemini API and can cause validation errors. `type` fields (`integer`, `number`) are sufficient.
3.  **Type Validation:**
    - The agent checks that all `type` fields use supported JSON Schema types (e.g., `object`, `array`, `string`, `number`, `integer`, `boolean`).
4.  **Structure Validation:**
    - The agent verifies the overall structure conforms to the expected format for a Gemini tool, including the presence of `name`, `description`, and `parameters`.
5.  **Generate Report:** The agent compiles a validation report based on the findings.

## 5. Expected Output

A JSON object containing the validation results.

- **On Success:**
  ```json
  {
    "status": "success",
    "message": "Schema is compatible with the Gemini API.",
    "sanitized_schema": { ... }
  }
  ```
- **On Failure:**
  ```json
  {
    "status": "failure",
    "message": "Schema validation failed.",
    "errors": [
      {
        "path": "properties.user_id.format",
        "error": "Unsupported format 'int64' found. Please remove."
      },
      {
        "path": "properties.email.type",
        "error": "Unsupported type 'email' found. Use type 'string'."
      }
    ]
  }
  ```

## 6. Error Handling

- **Invalid Input:** If the input `schema` is not a valid JSON object, the skill returns a `failure` status with a descriptive error message.
- **Missing Required Fields:** If top-level required fields like `function` or `parameters` are missing, the skill reports the structural error.
