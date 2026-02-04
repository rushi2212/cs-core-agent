import { useState } from "react";

const MCQBlock = ({ question, options, onSubmit, isLoading }) => {
  const [selectedOption, setSelectedOption] = useState(null);

  const handleSubmit = () => {
    if (selectedOption !== null) {
      onSubmit(selectedOption);
      setSelectedOption(null);
    }
  };

  if (!question) {
    return (
      <div className="card text-center py-8">
        <p className="text-gray-500 text-lg">No MCQ available</p>
      </div>
    );
  }

  return (
    <div className="card">
      <div className="mb-6">
        <h3 className="text-lg font-bold text-gray-800 mb-4">{question}</h3>
        <div className="space-y-3">
          {options?.map((option, index) => (
            <label
              key={index}
              className={`flex items-center p-4 border-2 rounded-lg cursor-pointer transition-all ${
                selectedOption === index
                  ? "border-blue-500 bg-blue-50"
                  : "border-gray-200 hover:border-gray-300"
              }`}
            >
              <input
                type="radio"
                name="option"
                checked={selectedOption === index}
                onChange={() => setSelectedOption(index)}
                className="w-4 h-4"
              />
              <span className="ml-3 text-gray-700">{option}</span>
            </label>
          ))}
        </div>
      </div>
      <button
        onClick={handleSubmit}
        disabled={selectedOption === null || isLoading}
        className={`btn-primary w-full ${
          selectedOption === null || isLoading
            ? "opacity-50 cursor-not-allowed"
            : ""
        }`}
      >
        {isLoading ? "Checking..." : "Submit Answer"}
      </button>
    </div>
  );
};

export default MCQBlock;
