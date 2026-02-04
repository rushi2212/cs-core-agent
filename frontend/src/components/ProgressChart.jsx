import {
  LineChart,
  Line,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
} from "recharts";

const ProgressChart = ({ data = [] }) => {
  const mockData = [
    { name: "Operating Systems", completed: 8, total: 12 },
    { name: "DBMS", completed: 10, total: 15 },
    { name: "Networks", completed: 6, total: 10 },
    { name: "Data Structures", completed: 12, total: 12 },
  ];

  const progressData = data.length > 0 ? data : mockData;

  const performanceData = [
    { name: "Mon", score: 75 },
    { name: "Tue", score: 82 },
    { name: "Wed", score: 88 },
    { name: "Thu", score: 85 },
    { name: "Fri", score: 92 },
    { name: "Sat", score: 89 },
    { name: "Sun", score: 95 },
  ];

  const completionPercentage = (
    (progressData.reduce((sum, item) => sum + item.completed, 0) /
      progressData.reduce((sum, item) => sum + item.total, 0)) *
    100
  ).toFixed(1);

  const pieData = [
    { name: "Completed", value: parseFloat(completionPercentage) },
    { name: "Remaining", value: 100 - parseFloat(completionPercentage) },
  ];

  const COLORS = ["#10B981", "#EF4444"];

  return (
    <div className="space-y-8">
      {/* Overall Progress */}
      <div className="card">
        <h3 className="text-xl font-bold mb-4">Overall Progress</h3>
        <div className="flex items-center justify-between">
          <div className="flex-1">
            <div className="w-full bg-gray-200 rounded-full h-4 mr-4">
              <div
                className="bg-gradient-to-r from-green-500 to-blue-500 h-4 rounded-full transition-all duration-500"
                style={{ width: `${completionPercentage}%` }}
              ></div>
            </div>
            <p className="text-sm text-gray-600 mt-2">
              {completionPercentage}% Complete
            </p>
          </div>
          <div className="text-right">
            <p className="text-2xl font-bold text-green-600">
              {completionPercentage}%
            </p>
          </div>
        </div>
      </div>

      {/* Completion by Subject */}
      <div className="card">
        <h3 className="text-xl font-bold mb-4">Completion by Subject</h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={progressData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey="completed" fill="#10B981" name="Completed" />
            <Bar dataKey="total" fill="#3B82F6" name="Total" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Weekly Performance */}
      <div className="card">
        <h3 className="text-xl font-bold mb-4">Weekly Performance Score</h3>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={performanceData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" />
            <YAxis domain={[0, 100]} />
            <Tooltip />
            <Legend />
            <Line
              type="monotone"
              dataKey="score"
              stroke="#F59E0B"
              strokeWidth={2}
              dot={{ fill: "#F59E0B", r: 5 }}
              activeDot={{ r: 7 }}
              name="Score"
            />
          </LineChart>
        </ResponsiveContainer>
      </div>

      {/* Pie Chart */}
      <div className="card">
        <h3 className="text-xl font-bold mb-4">Overall Completion Rate</h3>
        <ResponsiveContainer width="100%" height={300}>
          <PieChart>
            <Pie
              data={pieData}
              cx="50%"
              cy="50%"
              labelLine={false}
              label={({ name, value }) => `${name}: ${value.toFixed(1)}%`}
              outerRadius={80}
              fill="#8884d8"
              dataKey="value"
            >
              {pieData.map((entry, index) => (
                <Cell
                  key={`cell-${index}`}
                  fill={COLORS[index % COLORS.length]}
                />
              ))}
            </Pie>
            <Tooltip formatter={(value) => `${value.toFixed(1)}%`} />
          </PieChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};

export default ProgressChart;
