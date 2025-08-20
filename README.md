# Simple Chatbot Test App

This is a minimal local web app for testing chatbot UI automation with Playwright.

## Features
- Simple chat interface in the browser
- Randomly replies with one of two preset answers
- Bot responses use the `.response-class` CSS class for easy Playwright selection

## How to Run

1. **Install Python 3** (if not already installed)

2. **Start the server**

   Open a terminal in the project directory and run:
   ```bash
   python main.py --url "localhost"
   ```
   This will start a local server at [http://localhost:8000](http://localhost:8000) and open it in your browser.

3. **Test with Playwright**

   Use your Playwright test command, for example:
   ```bash
   python main.py --url "localhost" \
                  --input "data/queries.csv" \
                  --output "data/results.csv" \
                  --input-selector "#query-input" \
                  --submit-selector "#submit-button"
   ```
   Make sure your Playwright script is configured to wait for `.response-class` for bot answers.

## Customization
- Edit `index.html` to change questions, answers, or UI.
- The bot's answers are randomized from the `qaPairs` array in the script section.

## Notes
- No backend or database is used; all logic is in the frontend.
- For testing only; not for production use.
