export type ChatRole = 'user' | 'assistant';

export interface ChatMessage {
  role: ChatRole;
  content: string;
}

export interface ToolCall {
  name: string;
  input: string;
  output: string;
}

export interface ChatResponse {
  answer: string;
  tool_calls: ToolCall[];
}
