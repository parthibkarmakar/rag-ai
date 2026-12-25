import { useState } from "react";
import DocumentUpload from "../components/DocumentUpload";
import MessageInput from "../components/MessageInput";

function Chat() {
  const [messages, setMessages] = useState([]);

  const handleMessageSent = (newMessage) => {
    setMessages((previousMessages) => [
      ...previousMessages,
      newMessage,
    ]);
  };

  return (
    <div className="max-w-4xl mx-auto">
      <h2 className="text-2xl font-bold text-slate-800">
        Ask Your Documents
      </h2>

      <p className="text-slate-500 mt-2">
        Upload your documents and ask questions using AI.
      </p>

      <DocumentUpload />

      <div className="bg-white border border-slate-200 rounded-xl p-6 mt-6 min-h-64">
        {messages.length === 0 ? (
          <p className="text-slate-400 text-center mt-16">
            Your conversation will appear here.
          </p>
        ) : (
          messages.map((message, index) => (
            <div key={index} className="mb-6">
              <div className="bg-blue-50 p-4 rounded-lg">
                <p className="font-semibold text-slate-800">
                  You:
                </p>
                <p className="text-slate-700 mt-1">
                  {message.question}
                </p>
              </div>

              <div className="mt-3 p-4 bg-slate-50 rounded-lg">
                <p className="font-semibold text-slate-800">
                  AI Assistant:
                </p>
                <p className="text-slate-700 mt-1">
                  {message.answer}
                </p>

                <div className="mt-3">
                  <p className="text-sm font-semibold text-slate-600">
                    Sources:
                  </p>

                  {message.sources.map((source, sourceIndex) => (
                    <p
                      key={sourceIndex}
                      className="text-sm text-slate-500 mt-1"
                    >
                      📄 {source.source} (Chunk {source.chunk})
                    </p>
                  ))}
                </div>
              </div>
            </div>
          ))
        )}
      </div>

      <MessageInput onMessageSent={handleMessageSent} />
    </div>
  );
}

export default Chat;