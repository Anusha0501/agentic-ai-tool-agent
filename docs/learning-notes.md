# Learning Notes

## Tool Calling

Tool calling means the model can choose a named function, provide structured input, receive the result, and use that result in a final answer. In this project, the backend exposes calculator, weather, and search tools to the agent service.

## Function Calling

Function calling is the provider-level version of tool calling. OpenAI, Gemini, and other providers can return a structured function-call request instead of plain text. Frameworks such as LangChain normalize those provider differences.

## Agent Loop

A basic agent loop follows this cycle:

1. Read the user request.
2. Decide whether a tool is needed.
3. Call the tool.
4. Observe the result.
5. Decide whether more tools are needed.
6. Return the final answer.

## ReAct Framework

ReAct stands for Reasoning and Acting. It teaches the model to alternate between deciding what to do and acting through tools. For safety, production systems should log reasoning traces internally but avoid exposing hidden chain-of-thought to end users.

## Thought, Action, Observation

- Thought: the model decides what information or computation is needed.
- Action: the agent calls a tool such as calculator, weather, or search.
- Observation: the tool returns a result that the model uses to answer.

## Beginner Mental Model

Think of the LLM as the brain, tools as hands, FastAPI as the nervous system, React as the face, and Docker as the shipping box.
