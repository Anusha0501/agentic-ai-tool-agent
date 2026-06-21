# Interview Preparation

## 20 Interview Questions

1. What is a tool-using AI agent?
2. Why should an agent use a calculator tool instead of relying on the LLM?
3. What is the difference between tool calling and function calling?
4. What does LangChain provide in an agent application?
5. When would you choose LangGraph instead of a basic LangChain agent?
6. What is the ReAct pattern?
7. What are Thought, Action, and Observation?
8. Why should API keys stay on the backend?
9. How do you prevent unsafe calculator execution?
10. What is retrieval-augmented generation?
11. How does Tavily search help reduce hallucination?
12. What should be logged in a production AI agent?
13. How do you monitor LLM cost and latency?
14. How do you handle tool failures gracefully?
15. Why is request validation important in FastAPI?
16. What is CORS and why does the app need it?
17. How does React state management work in the chat UI?
18. How would you add authentication?
19. How would you test an agentic system?
20. How would you evaluate answer quality?

## 10 System Design Questions

1. Design a customer-support AI agent with tools.
2. Design an AI travel assistant with weather and search.
3. Design a multi-tenant agent platform.
4. Design observability for LLM tool calls.
5. Design secure secret management for AI APIs.
6. Design a fallback strategy across OpenAI and Gemini.
7. Design an agent memory system.
8. Design rate limiting for public AI chat.
9. Design human-in-the-loop approval for risky tools.
10. Design a scalable deployment for many concurrent chats.

## Resume Bullet Points

- Built a full-stack tool-using AI agent with React, FastAPI, LangChain-compatible LLM providers, Tavily search, weather lookup, and safe calculator execution.
- Implemented a production-style backend architecture with request validation, environment-based configuration, tool isolation, and Docker deployment.
- Designed a chat frontend that displays assistant responses and transparent tool-call traces for improved user trust.
- Documented agent architecture, deployment steps, ReAct concepts, and interview preparation materials for beginner AI engineering learners.

## Common Beginner Mistakes

- Putting API keys in frontend code.
- Trusting the LLM for exact arithmetic.
- Exposing hidden chain-of-thought instead of concise reasoning summaries.
- Building all files at once without understanding each layer.
- Ignoring timeouts, errors, and missing API keys.
- Not testing tools independently.
- Treating search results as always correct.
- Forgetting CORS configuration during frontend-backend integration.
