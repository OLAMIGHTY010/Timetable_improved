# SMO Timetable Generator - Complete Setup Guide

## ✅ What Has Been Completed

### 1. **Tailwind CSS Installation & Configuration**

- ✨ Installed Tailwind CSS with PostCSS and Autoprefixer
- 📄 Created `tailwind.config.js` with custom theme extensions
- 📦 Created `postcss.config.js` for proper processing
- 🎨 Replaced basic CSS with Tailwind directives in `index.css`

### 2. **Frontend UI/UX Improvements**

The application now features:

- **Modern Design**: Gradient backgrounds, rounded corners, shadows, and smooth transitions
- **Responsive Layout**: Works perfectly on mobile, tablet, and desktop screens using Tailwind's responsive utilities
- **Color Scheme**:
  - Blue for primary actions (Generate Preview)
  - Green for export actions (Download Excel)
  - Orange for leave management
  - Purple & Pink gradients for summaries
- **Better Components**:
  - Sticky configuration panel on the left
  - Organized sections with cards and borders
  - Enhanced badge-style officer tags
  - Improved form inputs with focus states
  - Professional tables with hover effects
  - Error alert banner for better error handling
  - Emoji icons for visual clarity

### 3. **Backend-Frontend Connection**

- ✅ Backend configured with CORS for all localhost origins
- 🔌 API endpoints properly connected:
  - `POST /generate/preview` - Generates and returns timetable preview + summary
  - `POST /generate/excel` - Generates downloadable Excel file
  - `GET /` - Health check endpoint
  - `GET /health` - API status verification

### 4. **Error Handling**

- ✅ Frontend error states now displayed in UI instead of alerts
- ✅ Proper error messages from backend are shown to users
- ✅ Loading states for async operations
- ✅ Disabled states for buttons when data isn't ready

### 5. **Type Safety**

- ✅ Added proper TypeScript types for all state variables
- ✅ Better error handling with proper type annotations

## 🚀 Running the Application

### Prerequisites

- Node.js (v18+)
- Python 3.8+
- pip package manager

### Start the Backend

```bash
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Expected output:

```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Start the Frontend

```bash
cd frontend
npm run dev
```

Expected output:

```
VITE v7.x.x  ready in xxx ms
➜  Local:   http://localhost:5173/ (or 5174 if 5173 is in use)
```

### Access the Application

Open your browser and navigate to:

- **Frontend**: http://localhost:5173 (or http://localhost:5174)
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (Swagger UI)

## 📋 Features Overview

### Configuration Panel (Left Sidebar)

- **Year Input**: Select the year for timetable generation
- **Month Dropdown**: Choose month with proper labels (January, February, etc.)
- **Generate Preview Button**: Creates the timetable (shows loading state)
- **Download Excel Button**: Exports to Excel (disabled until preview is generated)

### Officers Management

- Add officers with "+ Add Officer" button
- Remove officers with × button on each tag
- Default 9 officers included (Officer_1 through Officer_9)

### Leave Management

- **Compact Summary**: Shows all officers with leave ranges in a single view with minimize/maximize toggle.
- **Officer-Selective Picker**: Click "✓ Select Officer Leave" toggle to open officer selection.
- **Officer List**: Displays all officers in a grid; click an officer to edit their leave.
- **Date Range Selection**: Calendar picker supports **start/end range** selection (click once for start, click again for end).
- **Constraints**: Only two dates may be chosen; selecting a second date before the first swaps automatically.
- **Auto-Collapse**: Once both start and end dates are selected, the picker automatically collapses.
- **Edit Existing**: Click the "Edit" button next to any leave summary to modify that officer's range.
- **Clear Leave**: Use the "Clear Leave" button to remove an officer's range.
- **Close Control**: Use "✕ Close" to collapse the picker without losing data.

### Results Display

- **Shift Summary Table**: Shows morning vs night shift count per officer
- **Daily Schedule Table**: Complete timetable with dates and assigned officers
- Tables are responsive with alternating row colors and hover effects

## 🔌 API Endpoints

### Generate Preview

```
POST /generate/preview
Content-Type: application/json

{
  "year": 2026,
  "month": 3,
  "officers": ["Officer_1", "Officer_2", ...],
  "leave_schedule": [
    {
      "officer": "Officer_1",
      "dates": ["2026-03-15", "2026-03-16"]  # start and end (inclusive). A single-date array is allowed.
    }
  ]
}

Response:
{
  "schedule": [
    {
      "Date": "01-Mar-2026",
      "Morning Shift (7AM-5PM)": "Officer_1, Officer_2",
      "Night Shift (5PM-7AM)": "Officer_3, Officer_4"
    }
  ],
  "summary": [
    {
      "Officer": "Officer_1",
      "Morning Shifts": 10,
      "Night Shifts": 9
    }
  ]
}
```

### Download Excel

```
POST /generate/excel
Content-Type: application/json

(Same payload as generate/preview)

Response: Binary Excel file
```

## 📦 Dependencies

### Frontend

- **React 19.2.0**: UI framework
- **TypeScript 5.9**: Type safety
- **Vite 7.2**: Build tool
- **Tailwind CSS 3.x**: Styling (just installed)
- **axios 1.13**: HTTP client
- **react-select 5.10**: Officer selector
- **react-datepicker 9.1**: Date picker for leave days

### Backend

- **FastAPI**: Web framework
- **pandas**: Data manipulation
- **xlsxwriter**: Excel file generation
- **uvicorn**: ASGI server
- **pydantic**: Data validation

## ✨ Styling Highlights

### Tailwind Classes Used

- **Layout**: `grid`, `flex`, `max-w-7xl`, `mx-auto`, `gap-8`
- **Colors**: `bg-blue-600`, `text-gray-900`, `border-orange-500`
- **Spacing**: `p-6`, `mb-4`, `mt-8`, `px-4`, `py-2`
- **Typography**: `text-4xl`, `font-bold`, `text-gray-600`
- **Effects**: `shadow-lg`, `rounded-lg`, `hover:bg-blue-50`, `transition`
- **Responsive**: `sm:`, `lg:` prefixes for mobile/tablet/desktop

## 🐛 Troubleshooting

### Backend won't start

```bash
# Make sure you're in the backend directory
cd ./backend

# Install dependencies if not already done
pip install -r requirements.txt

# Run with Python
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend shows "Cannot connect to backend"

- Verify backend is running on http://localhost:8000
- Check the API_BASE URL in App.tsx matches your backend URL
- Verify CORS is enabled in FastAPI

### Port already in use

- For backend: `python -m uvicorn app.main:app --port 8001` (change port)
- For frontend: `npm run dev -- --port 5175` (change port)
- Then update API_BASE in App.tsx accordingly

### Excel download failing

- Ensure xlsxwriter is installed: `pip install xlsxwriter`
- Check that at least 4 officers are available for the requested period
- Ensure leave dates are valid and within the selected month

## 📱 Responsive Design

The application is fully responsive:

- **Mobile (< 640px)**: Single column layout, stacked cards
- **Tablet (640px - 1024px)**: Two column layout
- **Desktop (> 1024px)**: Three column layout with sticky sidebar

## 🎯 Next Steps (Optional Enhancements)

1. Add authentication/login
2. Store timetables in database
3. Add email notifications for published schedules
4. Implement annual leave tracking
5. Add shift preferences UI
6. Export to iCal format
7. Dark mode toggle

---

**Status**: ✅ Ready to use!
**Last Updated**: February 16, 2026
