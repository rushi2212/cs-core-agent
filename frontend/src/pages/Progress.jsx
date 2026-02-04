import { useEffect, useState } from "react";
import { getProgress } from "../services/api";

const Progress = () => {
  const [progressData, setProgressData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadProgress();
  }, []);

  const loadProgress = async () => {
    try {
      setLoading(true);
      const res = await getProgress();
      setProgressData(res.data);
    } catch (error) {
      console.error("Error loading progress:", error);
      setProgressData({ progress: [], subjectStats: {} });
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-50">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-4 border-gray-200 border-t-blue-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading your progress...</p>
        </div>
      </div>
    );
  }

  const subjects = Object.keys(progressData?.subjectStats || {});
  const totalCompleted = subjects.reduce(
    (sum, s) => sum + (progressData?.subjectStats[s]?.completed || 0),
    0,
  );
  const totalConcepts = subjects.reduce(
    (sum, s) => sum + (progressData?.subjectStats[s]?.total || 0),
    0,
  );
  const overallProgress =
    totalConcepts > 0 ? Math.round((totalCompleted / totalConcepts) * 100) : 0;

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-3">
            Your Progress
          </h1>
          <p className="text-gray-600 text-lg">
            Track your learning journey and achievements
          </p>
        </div>

        {/* Overall Stats */}
        <div className="bg-blue-600 rounded-lg shadow-sm p-8 mb-8 text-white">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="text-center">
              <div className="text-5xl font-bold mb-2">
                {overallProgress}%
              </div>
              <div className="text-blue-100 text-sm">Overall Progress</div>
            </div>
            <div className="text-center">
              <div className="text-5xl font-bold mb-2">
                {totalCompleted}
              </div>
              <div className="text-blue-100 text-sm">Concepts Completed</div>
            </div>
            <div className="text-center">
              <div className="text-5xl font-bold mb-2">
                {subjects.length}
              </div>
              <div className="text-blue-100 text-sm">Active Subjects</div>
            </div>
          </div>
        </div>

        {/* Subject Progress Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
          {subjects.map((subject) => {
            const stats = progressData.subjectStats[subject];
            const progress =
              stats.total > 0
                ? Math.round((stats.completed / stats.total) * 100)
                : 0;

            return (
              <div key={subject} className="bg-white rounded-lg shadow-sm p-6 border border-gray-200">
                <div className="flex items-center justify-between mb-4">
                  <h3 className="text-2xl font-semibold text-gray-900">
                    {subject}
                  </h3>
                  <div className="text-3xl font-bold text-blue-600">
                    {progress}%
                  </div>
                </div>

                {/* Progress Bar */}
                <div className="w-full bg-gray-200 rounded-full h-3 mb-4">
                  <div
                    className="bg-blue-600 h-3 rounded-full transition-all duration-500"
                    style={{ width: `${progress}%` }}
                  ></div>
                </div>

                <div className="grid grid-cols-2 gap-4 text-center">
                  <div className="bg-gray-50 rounded-lg p-3 border border-gray-200">
                    <div className="text-2xl font-bold text-gray-900">
                      {stats.completed}
                    </div>
                    <div className="text-xs text-gray-600">Completed</div>
                  </div>
                  <div className="bg-gray-50 rounded-lg p-3 border border-gray-200">
                    <div className="text-2xl font-bold text-gray-900">
                      {stats.avgScore}%
                    </div>
                    <div className="text-xs text-gray-600">Avg Score</div>
                  </div>
                </div>
              </div>
            );
          })}
        </div>

        {/* Recent Activity */}
        <div className="bg-white rounded-lg shadow-sm p-6 border border-gray-200">
          <h2 className="text-2xl font-semibold text-gray-900 mb-6">
            Recent Activity
          </h2>
          {progressData?.progress && progressData.progress.length > 0 ? (
            <div className="space-y-3">
              {progressData.progress.slice(0, 10).map((item, idx) => (
                <div
                  key={idx}
                  className="flex items-center justify-between p-4 bg-gray-50 rounded-lg border border-gray-200 hover:bg-gray-100 transition-colors duration-200"
                >
                  <div>
                    <h4 className="font-semibold text-gray-900">
                      {item.subject}
                    </h4>
                    <p className="text-sm text-gray-600">{item.concept}</p>
                  </div>
                  <div className="text-right">
                    <div className="flex items-center">
                      <div
                        className={`text-2xl font-bold mr-2 ${
                          item.mcq_score >= 90
                            ? "text-green-600"
                            : item.mcq_score >= 70
                              ? "text-blue-600"
                              : "text-orange-600"
                        }`}
                      >
                        {item.mcq_score}%
                      </div>
                      {item.solved && <span className="text-xl">✓</span>}
                    </div>
                    <p className="text-xs text-gray-500">
                      {new Date(item.date).toLocaleDateString()}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-12 text-gray-400">
              <svg
                className="w-16 h-16 mx-auto mb-4"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"
                />
              </svg>
              <p className="text-lg">
                No activity yet. Start learning to see your progress!
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Progress;
