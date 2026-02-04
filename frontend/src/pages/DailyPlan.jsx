import { useEffect, useState } from "react";
import {
  getDailyPlan,
  submitProgress,
  getTheory,
  getMcqs,
} from "../services/api";

const DailyPlan = () => {
  const [plan, setPlan] = useState(null);
  const [loading, setLoading] = useState(true);
  const [selectedConcept, setSelectedConcept] = useState(null);
  const [theory, setTheory] = useState("");
  const [videos, setVideos] = useState([]);
  const [mcqs, setMcqs] = useState([]);
  const [showTheory, setShowTheory] = useState(false);
  const [showMCQs, setShowMCQs] = useState(false);
  const [loadingTheory, setLoadingTheory] = useState(false);
  const [loadingMcqs, setLoadingMcqs] = useState(false);
  const [selectedAnswers, setSelectedAnswers] = useState({});
  const [mcqResults, setMcqResults] = useState(null);
  const [completedConcepts, setCompletedConcepts] = useState(new Set());

  const subjectIcons = {
    OOPS: "🎯",
    DBMS: "🗄️",
    OS: "💻",
    CN: "🌐",
  };

  useEffect(() => {
    loadPlan();
  }, []);

  const loadPlan = async () => {
    try {
      setLoading(true);
      const res = await getDailyPlan();
      setPlan(res.data.daily_plan);
    } catch (error) {
      console.error("Error loading plan:", error);
    } finally {
      setLoading(false);
    }
  };

  const startLearning = async (subject, concept) => {
    setSelectedConcept({ subject, concept });
    setShowTheory(true);
    setShowMCQs(false);
    setLoadingTheory(true);
    setTheory("");
    setVideos([]);

    try {
      // Load theory and videos
      const theoryRes = await getTheory({ subject, concept });
      setTheory(theoryRes.data.theory);
      setVideos(theoryRes.data.videos || []);
    } catch (error) {
      console.error("Error loading theory:", error);
      setTheory("Unable to load theory. Please try again.");
    } finally {
      setLoadingTheory(false);
    }
  };

  const startAssessment = async () => {
    setShowTheory(false);
    setShowMCQs(true);
    setSelectedAnswers({});
    setMcqResults(null);
    setLoadingMcqs(true);
    setMcqs([]);

    try {
      const res = await getMcqs({
        subject: selectedConcept.subject,
        concept: selectedConcept.concept,
      });
      setMcqs(res.data.mcqs || []);
    } catch (error) {
      console.error("Error loading MCQs:", error);
      setMcqs([]);
    } finally {
      setLoadingMcqs(false);
    }
  };

  const handleAnswerSelect = (questionIndex, answer) => {
    setSelectedAnswers((prev) => ({
      ...prev,
      [questionIndex]: answer,
    }));
  };

  const submitMCQs = () => {
    let correct = 0;
    const results = mcqs.map((mcq, idx) => {
      const isCorrect = selectedAnswers[idx] === mcq.correct_answer;
      if (isCorrect) correct++;
      return { ...mcq, selected: selectedAnswers[idx], isCorrect };
    });

    const score = Math.round((correct / mcqs.length) * 100);
    setMcqResults({ results, score, correct, total: mcqs.length });
  };

  const finishConcept = async () => {
    if (!mcqResults) {
      alert("Please complete the MCQs first!");
      return;
    }

    try {
      await submitProgress({
        subject: selectedConcept.subject,
        concept: selectedConcept.concept,
        mcq_score: mcqResults.score,
        solved: mcqResults.score >= 70,
      });

      setCompletedConcepts(
        (prev) =>
          new Set([
            ...prev,
            `${selectedConcept.subject}-${selectedConcept.concept}`,
          ]),
      );

      const message =
        mcqResults.score >= 70
          ? `✅ Great job! ${selectedConcept.concept} completed with ${mcqResults.score}%! The next concept will be generated.`
          : `📝 ${selectedConcept.concept} attempted with ${mcqResults.score}%. Keep practicing!`;

      alert(message);
      setShowTheory(false);
      setShowMCQs(false);
      setSelectedConcept(null);

      // Reload plan to get next concept
      loadPlan();
    } catch (error) {
      console.error("Error submitting progress:", error);
      alert("Progress recorded locally!");
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-indigo-100 via-purple-50 to-pink-100">
        <div className="text-center">
          <div className="relative inline-block mb-6">
            <div className="animate-spin rounded-full h-20 w-20 border-4 border-blue-200"></div>
            <div className="animate-spin rounded-full h-20 w-20 border-t-4 border-blue-600 absolute top-0 left-0"></div>
          </div>
          <p className="text-gray-700 text-lg font-semibold animate-pulse">
            Loading your daily plan...
          </p>
        </div>
      </div>
    );
  }

  // Theory View
  if (showTheory && selectedConcept) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50">
        <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          {/* Header */}
          <div className="bg-white/90 backdrop-blur-md rounded-2xl shadow-xl p-6 mb-6 border border-gray-200">
            <button
              onClick={() => {
                setShowTheory(false);
                setSelectedConcept(null);
              }}
              className="text-blue-600 hover:text-blue-800 font-semibold mb-4 flex items-center transition-all duration-300 hover:translate-x-1"
            >
              <svg
                className="w-5 h-5 mr-2"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M15 19l-7-7 7-7"
                />
              </svg>
              Back to Plan
            </button>
            <h2 className="text-4xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-purple-600">
              {subjectIcons[selectedConcept.subject]} {selectedConcept.subject}
            </h2>
            <p className="text-xl text-gray-700 mt-3 font-medium">
              {selectedConcept.concept}
            </p>
          </div>

          {/* Theory Content */}
          <div className="bg-white/90 backdrop-blur-md rounded-2xl shadow-xl p-8 mb-6 border border-gray-200">
            <h3 className="text-3xl font-bold text-gray-900 mb-6 flex items-center">
              <span className="text-4xl mr-3">📚</span> Learn the Concept
            </h3>
            {loadingTheory ? (
              <div className="flex flex-col items-center justify-center py-12">
                <div className="relative">
                  <div className="animate-spin rounded-full h-16 w-16 border-4 border-blue-200 mb-4"></div>
                  <div className="animate-spin rounded-full h-16 w-16 border-t-4 border-blue-600 absolute top-0"></div>
                </div>
                <p className="text-gray-600 mt-4 animate-pulse">
                  Loading theory content...
                </p>
              </div>
            ) : (
              <div className="prose prose-lg max-w-none">
                <div className="text-gray-700 leading-relaxed whitespace-pre-wrap">
                  {theory}
                </div>
              </div>
            )}
          </div>

          {/* YouTube Videos */}
          {videos.length > 0 && (
            <div className="bg-white rounded-lg shadow-sm p-8 mb-6 border border-gray-200">
              <h3 className="text-2xl font-semibold text-gray-900 mb-6">
                Recommended Videos
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                {videos.map((video, idx) => (
                  <a
                    key={idx}
                    href={video.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="block bg-gray-50 rounded-lg p-4 hover:bg-gray-100 transition-colors duration-200 border border-gray-200"
                  >
                    <h4 className="font-medium text-gray-900 text-sm line-clamp-2 mb-2">
                      {video.title}
                    </h4>
                    <p className="text-xs text-gray-600 mb-2">
                      {video.channel}
                    </p>
                    {video.description && (
                      <p className="text-xs text-gray-500 line-clamp-2">
                        {video.description}
                      </p>
                    )}
                  </a>
                ))}
              </div>
            </div>
          )}

          {/* Start Assessment Button */}
          <div className="bg-white rounded-lg shadow-sm p-6 border border-gray-200">
            <button
              onClick={startAssessment}
              className="w-full px-8 py-4 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors duration-200 font-medium"
            >
              Start Assessment
            </button>
          </div>
        </div>
      </div>
    );
  }

  // MCQ Assessment View
  if (showMCQs && selectedConcept) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-50 via-white to-pink-50">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          {/* Header */}
          <div className="bg-white rounded-xl shadow-lg p-6 mb-6">
            <button
              onClick={() => {
                setShowMCQs(false);
                setShowTheory(true);
              }}
              className="text-blue-600 hover:text-blue-800 font-semibold mb-4 flex items-center"
            >
              <svg
                className="w-5 h-5 mr-2"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M15 19l-7-7 7-7"
                />
              </svg>
              Back to Theory
            </button>
            <h2 className="text-3xl font-bold text-gray-900">
              {subjectIcons[selectedConcept.subject]} {selectedConcept.subject}
            </h2>
            <p className="text-xl text-gray-600 mt-2">
              {selectedConcept.concept} - Assessment
            </p>
          </div>

          {/* Loading MCQs */}
          {loadingMcqs && (
            <div className="bg-white rounded-xl shadow-lg p-12 mb-6">
              <div className="flex flex-col items-center justify-center">
                <div className="relative inline-block mb-4">
                  <div className="animate-spin rounded-full h-16 w-16 border-4 border-blue-200"></div>
                  <div className="animate-spin rounded-full h-16 w-16 border-t-4 border-blue-600 absolute top-0 left-0"></div>
                </div>
                <p className="text-gray-600 text-lg animate-pulse">
                  Generating MCQ questions...
                </p>
              </div>
            </div>
          )}

          {/* MCQs */}
          {!loadingMcqs && (
            <div className="space-y-6">
              {mcqs.map((mcq, idx) => (
                <div key={idx} className="bg-white rounded-xl shadow-lg p-6">
                  <h3 className="text-lg font-bold text-gray-900 mb-4">
                    Question {idx + 1}: {mcq.question}
                  </h3>
                  <div className="space-y-3">
                    {mcq.options.map((option, optIdx) => {
                      const isSelected = selectedAnswers[idx] === option;
                      const showResult = mcqResults !== null;
                      const isCorrect =
                        showResult && option === mcq.correct_answer;
                      const isWrong =
                        showResult &&
                        isSelected &&
                        option !== mcq.correct_answer;

                      return (
                        <button
                          key={optIdx}
                          onClick={() =>
                            !showResult && handleAnswerSelect(idx, option)
                          }
                          disabled={showResult}
                          className={`w-full text-left px-4 py-3 rounded-lg border-2 transition-all ${
                            isCorrect
                              ? "border-green-500 bg-green-50"
                              : isWrong
                                ? "border-red-500 bg-red-50"
                                : isSelected
                                  ? "border-blue-500 bg-blue-50"
                                  : "border-gray-300 hover:border-blue-400"
                          }`}
                        >
                          <div className="flex items-center justify-between">
                            <span>{option}</span>
                            {showResult && isCorrect && (
                              <span className="text-green-600">✓</span>
                            )}
                            {showResult && isWrong && (
                              <span className="text-red-600">✗</span>
                            )}
                          </div>
                        </button>
                      );
                    })}
                  </div>
                  {mcqResults && (
                    <div className="mt-4 p-4 bg-blue-50 rounded-lg">
                      <p className="text-sm text-gray-700">
                        <strong>Explanation:</strong> {mcq.explanation}
                      </p>
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}

          {/* Results and Actions */}
          {mcqResults && (
            <div className="bg-white/90 backdrop-blur-md rounded-2xl shadow-xl p-8 mt-6 border border-gray-200">
              <h3 className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-pink-600 mb-6">
                Results
              </h3>
              <div className="flex items-center justify-between mb-8">
                <div>
                  <p className="text-lg text-gray-700">
                    Score:{" "}
                    <span
                      className={`font-extrabold text-4xl ${
                        mcqResults.score >= 90
                          ? "text-green-600"
                          : mcqResults.score >= 70
                            ? "text-blue-600"
                            : "text-orange-600"
                      }`}
                    >
                      {mcqResults.score}%
                    </span>
                  </p>
                  <p className="text-gray-600 mt-2">
                    {mcqResults.correct} out of {mcqResults.total} correct
                  </p>
                </div>
                <div
                  className={`text-7xl ${
                    mcqResults.score >= 70 ? "animate-bounce" : "animate-pulse"
                  }`}
                >
                  {mcqResults.score >= 90
                    ? "🎉"
                    : mcqResults.score >= 70
                      ? "✅"
                      : "📚"}
                </div>
              </div>
              <button
                onClick={finishConcept}
                className="w-full px-6 py-5 bg-gradient-to-r from-green-500 via-green-600 to-emerald-600 text-white rounded-2xl hover:from-green-600 hover:via-green-700 hover:to-emerald-700 transition-all duration-300 font-bold text-lg shadow-lg hover:shadow-2xl transform hover:scale-105"
              >
                🎯 Mark as Completed
              </button>
            </div>
          )}

          {!mcqResults && mcqs.length > 0 && (
            <div className="mt-6">
              <button
                onClick={submitMCQs}
                disabled={Object.keys(selectedAnswers).length !== mcqs.length}
                className="w-full px-6 py-5 bg-gradient-to-r from-blue-500 via-blue-600 to-purple-600 text-white rounded-2xl hover:from-blue-600 hover:via-purple-600 hover:to-pink-600 transition-all duration-300 font-bold text-lg shadow-lg hover:shadow-2xl transform hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none"
              >
                📝 Submit Answers
              </button>
            </div>
          )}
        </div>
      </div>
    );
  }

  // Plan List View
  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-100 via-purple-50 to-pink-100">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-5xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 mb-3">
            📅 Today's Learning Plan
          </h1>
          <p className="text-gray-700 text-lg font-medium">
            Your personalized daily concepts to master
          </p>
        </div>

        {/* Plan Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          {plan &&
            Object.keys(plan).map((subject, index) => {
              const concept = plan[subject].concept;
              const isCompleted = completedConcepts.has(
                `${subject}-${concept}`,
              );

              return (
                <div
                  key={subject}
                  className={`bg-white/90 backdrop-blur-md rounded-3xl shadow-xl hover:shadow-2xl transition-all duration-500 p-8 border-2 transform hover:scale-105 ${
                    isCompleted
                      ? "border-green-500 bg-gradient-to-br from-green-50 to-emerald-50"
                      : "border-transparent hover:border-blue-300"
                  }`}
                  style={{
                    animationDelay: `${index * 150}ms`,
                    animation: "fadeInUp 0.6s ease-out forwards",
                  }}
                >
                  <div className="flex items-start justify-between mb-6">
                    <div className="flex items-center">
                      <div
                        className={`text-5xl mr-4 transition-transform duration-300 ${
                          isCompleted ? "animate-bounce" : ""
                        }`}
                      >
                        {subjectIcons[subject]}
                      </div>
                      <div>
                        <h3 className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-purple-600">
                          {subject}
                        </h3>
                        <p className="text-gray-600 text-sm mt-1">
                          {plan[subject].reason}
                        </p>
                      </div>
                    </div>
                    {isCompleted && (
                      <span className="text-4xl animate-pulse">✅</span>
                    )}
                  </div>

                  <div className="bg-gradient-to-r from-blue-100 via-purple-100 to-pink-100 rounded-2xl p-5 mb-6 shadow-inner">
                    <p className="text-sm font-bold text-gray-700 mb-2">
                      Today's Concept
                    </p>
                    <p className="text-2xl font-bold text-gray-900">
                      {concept}
                    </p>
                  </div>

                  <button
                    onClick={() => startLearning(subject, concept)}
                    disabled={isCompleted}
                    className={`w-full px-6 py-4 rounded-2xl font-bold text-lg transition-all duration-300 transform shadow-lg ${
                      isCompleted
                        ? "bg-gray-300 text-gray-500 cursor-not-allowed"
                        : "bg-gradient-to-r from-blue-500 via-blue-600 to-purple-600 text-white hover:from-blue-600 hover:via-purple-600 hover:to-pink-600 hover:scale-105 hover:shadow-xl"
                    }`}
                  >
                    {isCompleted ? "✅ Completed" : "🚀 Start Learning"}
                  </button>
                </div>
              );
            })}
        </div>
      </div>
    </div>
  );
};

export default DailyPlan;
