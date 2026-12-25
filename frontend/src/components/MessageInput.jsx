import { useState } from "react";
import { sendChatMessage } from "../services/api";

function MessageInput({ onMessageSent }) {
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSend = async () => {
    if (!message.trim() || loading) return;

    const question = message.trim();
    setLoading(true);

    try {
      const data = await sendChatMessage(question);
      onMessageSent({
        question,
        answer: data.answer,
        sources: data.sources,
      });
      setMessage("");
    } catch (error) {
      alert("Error: " + error.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex gap-3 mt-6">
      <input
        type="text"
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter") handleSend();
        }}
        placeholder="Ask something about your documents..."
        className="flex-1 border border-slate-300 rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-blue-500"
      />

      <button
        onClick={handleSend}
        disabled={loading}
        className="bg-blue-600 hover:bg-blue-700 disabled:bg-blue-400 text-white px-6 py-3 rounded-lg font-medium"
      >
        {loading ? "Thinking..." : "Send"}
      </button>
    </div>
  );
}

export default MessageInput;