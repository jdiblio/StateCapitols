# US State Capitals Learning App

An interactive web application that teaches you US state capitals and the historical reasons why they were chosen.

## Features

- **Quiz Mode**: Test your knowledge with an interactive quiz
  - Type in your answer and get immediate feedback
  - See the correct answer and learn why that city became the capital
  - Track your score (correct/total)
  - Press Enter to submit answers

- **Browse Mode**: Explore all 50 states
  - View all states and capitals in one place
  - Search functionality to quickly find specific states
  - Read the historical context for each capital choice

## How to Run

1. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the Flask application:
   ```
   python app.py
   ```

3. Open your browser and go to:
   ```
   http://localhost:5000
   ```

## Project Structure

- `app.py` - Flask backend with API endpoints and state data
- `templates/index.html` - Main HTML page
- `static/style.css` - Styling and responsive design
- `static/script.js` - Interactive quiz and browse functionality

## API Endpoints

- `GET /` - Main application page
- `GET /api/states` - Get all states and their data
- `GET /api/random` - Get a random state for quiz mode
- `GET /api/state/<state_name>` - Get specific state information

Enjoy learning about US state capitals!
