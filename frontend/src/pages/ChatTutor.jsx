import { useState } from "react";
import { chatTutor } from "../services/api";

const ChatTutor = () => {
  const [subject, setSubject] = useState("OS");
  const [question, setQuestion] = useState("");
  const [chatHistory, setChatHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  const subjects = [
    { value: "OOPS", label: "Object-Oriented Programming", icon: "🎯" },
    { value: "DBMS", label: "Database Management", icon: "🗄️" },
    { value: "OS", label: "Operating Systems", icon: "💻" },
    { value: "CN", label: "Computer Networks", icon: "🌐" },
  ];

  const ask = async () => {
    if (!question.trim()) {
      alert("Please enter a question");
      return;
    }

    setLoading(true);
    const newMessage = { role: "user", content: question, subject };
    setChatHistory((prev) => [...prev, newMessage]);

    try {
      const res = await chatTutor({ subject, question });
      const aiMessage = { role: "assistant", content: res.data.answer };
      setChatHistory((prev) => [...prev, aiMessage]);
      setQuestion("");
    } catch (error) {
      console.error("Chat error:", error);
      const errorMessage = {
        role: "assistant",
        content:
          "Sorry, I'm having trouble connecting to the AI service. Please try again.",
      };
      setChatHistory((prev) => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      ask();
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-3">
            AI Tutor Chat
          </h1>
          <p className="text-gray-600 text-lg">
            Ask questions and get instant explanations
          </p>
        </div>

        {/* Subject Selection */}
        <div className="bg-white rounded-lg shadow-sm p-6 mb-6 border border-gray-200">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Select Subject
            </label>
            <select
              value={subject}
              onChange={(e) => setSubject(e.target.value)}
              className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all duration-200"
            >
              {subjects.map((s) => (
                <option key={s.value} value={s.value}>
                  {s.icon} {s.label}
                </option>
              ))}
            </select>
          </div>
        </div>

        {/* Chat History */}
        <div className="bg-white/90 backdrop-blur-md rounded-2xl shadow-xl mb-6 h-96 overflow-y-auto border border-gray-200">
          {chatHistory.length === 0 ? (
            <div className="flex flex-col items-center justify-center h-full text-gray-400">
              <svg
                className="w-20 h-20 mb-4 animate-pulse"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z"
                />
              </svg>
              <p className="text-xl font-semibold">
                Start a conversation with your AI tutor
              </p>
            </div>
          ) : (
            <div className="p-6 space-y-4">
              {chatHistory.map((msg, idx) => (
                <div
                  key={idx}
                  className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"} animate-fadeIn`}
                >
                  <div
                    className={`max-w-3xl px-6 py-4 rounded-2xl shadow-lg ${
                      msg.role === "user"
                        ? "bg-gradient-to-r from-green-500 via-green-600 to-teal-600 text-white"
                        : "bg-gradient-to-r from-gray-100 to-gray-200 text-gray-900 border border-gray-300"
                    }`}
                  >
                    {msg.concept && (
                      <div className="text-xs font-semibold mb-2 opacity-75">
                        {msg.subject} → {msg.concept}
                      </div>
                    )}
                    <p className="whitespace-pre-wrap leading-relaxed">
                      {msg.content}
                    </p>
                  </div>
                </div>
              ))}
              {loading && (
                <div className="flex justify-start">
                  <div className="bg-gray-100 px-6 py-4 rounded-2xl">
                    <div className="flex space-x-2">
                      <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                      <div
                        className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"
                        style={{ animationDelay: "0.2s" }}
                      ></div>
                      <div
                        className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"
                        style={{ animationDelay: "0.4s" }}
                      ></div>
                    </div>
                  </div>
                </div>
              )}
            </div>
          )}
        </div>

        {/* Input Area */}
        <div className="bg-white/90 backdrop-blur-md rounded-2xl shadow-xl p-6 border border-gray-200">
          <div className="flex gap-3">
            <textarea
              rows="3"
              placeholder="Type your question here... (Press Enter to send, Shift+Enter for new line)"
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              onKeyPress={handleKeyPress}
              className="flex-1 px-5 py-4 border-2 border-gray-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-green-500 focus:border-transparent resize-none transition-all duration-200 bg-gradient-to-r from-green-50 to-teal-50 font-medium"
            />
            <button
              onClick={ask}
              disabled={loading || !question.trim()}
              className="px-10 py-4 bg-gradient-to-r from-green-500 via-green-600 to-teal-600 text-white rounded-xl hover:from-green-600 hover:via-green-700 hover:to-teal-700 transition-all duration-300 font-bold shadow-lg hover:shadow-2xl transform hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none"
            >
              {loading ? "...🤔" : "🚀 Send"}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ChatTutor;
