const SubjectCard = ({ subject, concept, onClick, completed }) => {
  return (
    <div
      onClick={onClick}
      className={`card cursor-pointer transform transition-all duration-200 hover:scale-105 ${
        completed
          ? "bg-green-50 border-l-4 border-green-500"
          : "hover:shadow-xl"
      }`}
    >
      <div className="flex justify-between items-start">
        <div className="flex-1">
          <h3 className="text-xl font-bold text-gray-800 mb-2">{subject}</h3>
          <p className="text-gray-600 font-semibold">{concept}</p>
        </div>
        {completed && <span className="text-2xl">✅</span>}
      </div>
      <div className="mt-4 text-sm text-gray-500">
        Click to study this concept
      </div>
    </div>
  );
};

export default SubjectCard;
