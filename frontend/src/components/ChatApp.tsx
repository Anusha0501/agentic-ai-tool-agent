import { FormEvent, useState } from 'react';
import { sendChatMessage } from '../api/chat';
import type { ChatMessage, ToolCall } from '../types/chat';

export function ChatApp() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [toolCalls, setToolCalls] = useState<ToolCall[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const trimmed = input.trim();
    if (!trimmed || isLoading) return;

    const nextMessages: ChatMessage[] = [...messages, { role: 'user', content: trimmed }];
    setMessages(nextMessages);
    setInput('');
    setError(null);
    setIsLoading(true);

    try {
      const response = await sendChatMessage(trimmed, nextMessages);
      setMessages([...nextMessages, { role: 'assistant', content: response.answer }]);
      setToolCalls(response.tool_calls);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Something went wrong');
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <main className="shell">
      <section className="hero">
        <p className="eyebrow">Tool-Using AI Agent</p>
        <h1>Ask questions that may need math, weather, or search tools.</h1>
        <p>Start in offline mode, then add API keys to enable live LLM, Tavily, and weather calls.</p>
      </section>

      <section className="chat-panel">
        <div className="messages" aria-live="polite">
          {messages.length === 0 && <p className="empty">Try: “What is 24 * 7?” or “Weather in London”.</p>}
          {messages.map((message, index) => (
            <article key={`${message.role}-${index}`} className={`message ${message.role}`}>
              <strong>{message.role === 'user' ? 'You' : 'Agent'}</strong>
              <p>{message.content}</p>
            </article>
          ))}
        </div>

        {toolCalls.length > 0 && (
          <aside className="tools">
            <h2>Tool calls</h2>
            {toolCalls.map((call, index) => (
              <pre key={`${call.name}-${index}`}>{`${call.name}(${call.input}) => ${call.output}`}</pre>
            ))}
          </aside>
        )}

        {error && <p className="error">{error}</p>}
        <form onSubmit={handleSubmit}>
          <input value={input} onChange={(event) => setInput(event.target.value)} placeholder="Ask the agent..." />
          <button type="submit" disabled={isLoading}>{isLoading ? 'Thinking…' : 'Send'}</button>
        </form>
      </section>
    </main>
  );
}
