# CS Core AI Tutor 🤖

A comprehensive AI-powered learning platform for Computer Science fundamentals built with React, Tailwind CSS, and FastAPI backend with integrated AI engine.

## Features

✨ **Modern UI with Tailwind CSS**
- Responsive design that works on all devices
- Beautiful gradient backgrounds and smooth transitions
- Intuitive navigation and user experience

📚 **Learning Management**
- Personalized daily learning plans
- Subject-wise concept tracking
- Progress visualization with charts

🤖 **AI-Powered Chat Tutor**
- Ask questions about CS concepts
- Get instant AI-powered explanations
- Support for 4 core CS subjects

📊 **Progress Tracking**
- Visual progress charts and analytics
- Performance metrics and statistics
- Achievement tracking system

🎯 **Key Subjects**
- Operating Systems (OS)
- Database Management Systems (DBMS)
- Computer Networks (CN)
- Object-Oriented Programming (OOPS)

## Tech Stack

### Frontend
- **React 19** - UI library
- **React Router DOM** - Client-side routing
- **Tailwind CSS 4** - Utility-first CSS framework
- **Recharts** - Data visualization library
- **Axios** - HTTP client
- **Vite** - Build tool

### Backend
- **FastAPI** - Modern Python web framework
- **Python 3.8+** - Programming language
- **MongoDB** - Database
- **Motor** - Async MongoDB driver
- **Pydantic** - Data validation
- **Groq/Ollama** - LLM integration

## Project Structure

```
cs-core-agent/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navigation.jsx      # Top navigation bar
│   │   │   ├── ChatBox.jsx         # Chat input component
│   │   │   ├── MCQBlock.jsx        # Multiple choice question block
│   │   │   ├── SubjectCard.jsx     # Subject display card
│   │   │   └── ProgressChart.jsx   # Progress visualization
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx       # Home page
│   │   │   ├── DailyPlan.jsx       # Today's learning plan
│   │   │   ├── ChatTutor.jsx       # AI chat interface
│   │   │   └── Progress.jsx        # Progress tracking
│   │   ├── services/
│   │   │   └── api.js              # API calls
│   │   ├── context/
│   │   │   └── UserContext.jsx     # User state management
│   │   ├── App.jsx                 # Main app component
│   │   ├── main.jsx                # Entry point
│   │   └── index.css               # Tailwind directives
│   ├── tailwind.config.js          # Tailwind configuration
│   ├── postcss.config.js           # PostCSS configuration
│   ├── vite.config.js              # Vite configuration
│   └── package.json
├── backend/
│   ├── src/
│   │   ├── config/
│   │   │   └── db.js               # Database config
│   │   ├── routes/
│   │   │   ├── plan.routes.js      # Daily plan endpoints
│   │   │   ├── chat.routes.js      # Chat endpoints
│   │   │   └── progress.routes.js  # Progress endpoints
│   │   ├── controllers/            # Business logic
│   │   ├── models/                 # Database models
│   │   ├── services/               # Service layer
│   │   └── app.js                  # Express app setup
│   └── package.json
└── README.md
```

## Installation & Setup

### Prerequisites
- Node.js (v18+)
- npm or yarn
- MongoDB (local or cloud)

### Frontend Setup

```bash
cd frontend
npm install
```

**Install Tailwind CSS dependencies:**
The following are already included in package.json:
- `tailwindcss` - CSS framework
- `postcss` - CSS processing
- `autoprefixer` - Vendor prefixes

### Backend Setup

```bash
cd backend
npm install
```

### Environment Variables

Create `.env` file in backend folder:
```env
PORT=5000
MONGODB_URI=mongodb://localhost:27017/cs-core-agent
NODE_ENV=development
```

## Running the Application

### Start Frontend
```bash
cd frontend
npm run dev
```
Frontend runs on `http://localhost:5173`

### Start Backend
```bash
cd backend
npm run dev
# or
node src/app.js
```
Backend runs on `http://localhost:5000`

## Tailwind CSS Configuration

### Customization
Edit `frontend/tailwind.config.js` to customize:
- Colors
- Typography
- Spacing
- Breakpoints

### Utility Classes
The project includes custom Tailwind components in `src/index.css`:
- `.btn-primary` - Primary button style
- `.btn-secondary` - Secondary button style
- `.btn-outline` - Outline button style
- `.card` - Card component style
- `.input-field` - Input field style

### Examples
```jsx
// Using predefined components
<button className="btn-primary">Learn Now</button>
<div className="card">Content here</div>
<input className="input-field" />

// Using Tailwind utilities
<div className="flex items-center justify-between bg-blue-500 text-white p-4 rounded-lg">
  Content
</div>
```

## API Endpoints

### Daily Plan
- `GET /api/plan` - Get daily learning plan

### Chat
- `POST /api/chat` - Get AI response
  - Body: `{ subject, concept, question }`

### Progress
- `POST /api/progress` - Submit progress
  - Body: `{ subject, concept, mcq_score, solved }`

## UI Features

### Dashboard
- Hero section with feature cards
- Statistics display
- Quick start section

### Daily Plan
- Subject cards with learning objectives
- Completion tracking
- Study tips section

### Chat Tutor
- Subject and concept selection
- Real-time chat interface
- Message history with timestamps

### Progress Tracker
- Overall progress bar
- Subject-wise completion charts
- Weekly performance graphs
- Achievement badges

## Styling Guide

### Colors Used
- **Primary**: Blue (#3B82F6)
- **Secondary**: Green (#10B981)
- **Accent**: Amber (#F59E0B)
- **Dark**: Gray (#1F2937)
- **Light**: Light Gray (#F9FAFB)

### Responsive Breakpoints
- Mobile: < 640px
- Tablet: 640px - 1024px
- Desktop: > 1024px

### Common Patterns
```jsx
// Responsive grid
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">

// Gradient background
<div className="bg-gradient-to-r from-blue-500 to-blue-600">

// Hover effects
<div className="transition-all duration-200 hover:scale-105">

// Responsive text
<h1 className="text-2xl md:text-4xl lg:text-6xl">
```

## Building for Production

### Frontend Build
```bash
cd frontend
npm run build
```
Output in `frontend/dist/`

### Backend Production
```bash
NODE_ENV=production node src/app.js
```

## Troubleshooting

### Tailwind CSS not working
- Clear cache: `rm -rf node_modules .next && npm install`
- Rebuild: `npm run build`
- Check `tailwind.config.js` includes all template paths

### API Connection Issues
- Ensure backend is running on port 5000
- Check CORS configuration in backend
- Verify `.env` file paths

### Port Conflicts
- Frontend: Change Vite port in `vite.config.js`
- Backend: Change `PORT` in `.env`

## Future Enhancements

- [ ] User authentication system
- [ ] Database persistence
- [ ] Advanced analytics
- [ ] Video tutorials integration
- [ ] Code playground
- [ ] Collaboration features
- [ ] Mobile app version
- [ ] Offline support

## Contributing

Feel free to submit issues and enhancement requests!

## License

MIT License - feel free to use this project for learning and development.

## Support

For questions or issues, please open an issue on the repository.

---

**Happy Learning! 🚀📚**
