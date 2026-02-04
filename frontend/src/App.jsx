import { BrowserRouter, Routes, Route } from "react-router-dom";
import Dashboard from "./pages/Dashboard";
import DailyPlan from "./pages/DailyPlan";
import ChatTutor from "./pages/ChatTutor";
import Progress from "./pages/Progress";
import Navigation from "./components/Navigation";
import { UserProvider } from "./context/UserContext";

const App = () => {
  return (
    <UserProvider>
      <BrowserRouter>
        <Navigation />
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/plan" element={<DailyPlan />} />
          <Route path="/chat" element={<ChatTutor />} />
          <Route path="/progress" element={<Progress />} />
        </Routes>
      </BrowserRouter>
    </UserProvider>
  );
};

export default App;
