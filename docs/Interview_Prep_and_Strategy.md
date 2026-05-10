# Interview Preparation & Strategy

## GitHub Proof Building Strategy (Day-wise)

**Day 1: Setup & Architecture**
- Initialize Git repository.
- Create folder structure (`src/`, `data/`, `outputs/`).
- Commit: `chore: initial project setup and folder structure`

**Day 2: Data Fetching**
- Add `sample_weather_data.json`.
- Create `api_client.py`.
- Commit: `feat: add api client module with simulation mode`

**Day 3: Data Parsing**
- Create `analyzer.py`.
- Commit: `feat: implement pandas parsing logic for weather json`

**Day 4: Alert Logic**
- Create `alert_system.py`.
- Commit: `feat: add threshold evaluation and alert generation logic`

**Day 5: Visualization & Reporting**
- Create `report_generator.py` and `main.py`.
- Commit: `feat: integrate modules and add csv report generation`

**Day 6: Documentation**
- Add `README.md` and this `docs/` folder.
- Add screenshots to `images/` (create this folder if needed).
- Commit: `docs: complete README and interview prep documentation`

---

## 10 Interview Questions & Answers

**1. Explain your project.**
*Answer:* "I built an automated Weather Forecast and Alert application in Python. It simulates fetching live weather data via an API client, processes complex JSON payloads into Pandas DataFrames, and evaluates real-time conditions against customizable thresholds (like high heat or rain). If thresholds are breached, it generates alert reports and exports the analyzed data to CSV for further business intelligence use."

**2. Why did you use simulation mode instead of a real API?**
*Answer:* "I wanted to ensure the code could run reliably without depending on a third-party service uptime or rate limits. The simulation perfectly mimics a real JSON response, allowing me to focus on demonstrating my data engineering, parsing, and automation skills. The `api_client` is modular, so swapping the mock data with a real `requests.get()` call takes just one line of code."

**3. What role does Pandas play in this project?**
*Answer:* "Pandas is used to flatten and structure the nested JSON data. By converting the data into DataFrames, I made it easier to iterate, filter, and eventually export to CSV for data analysts."

**4. How does your alert logic work?**
*Answer:* "The `AlertSystem` class is initialized with thresholds (e.g., Temp > 35°C). It iterates through the Pandas DataFrame rows, comparing current values to the thresholds. If a condition is met, it appends a formatted string to an alert list, which is later written to a text report."

**5. How did you handle API keys and sensitive information?**
*Answer:* "I used the `python-dotenv` package to load environment variables from a `.env` file. This file is added to `.gitignore` so it is never pushed to GitHub. I provided a `.env.example` file in the repo to guide users on what variables are required."

**6. Why did you separate the project into multiple modules (`src/`) instead of one big script?**
*Answer:* "Separation of concerns. Modularizing the code into `api_client`, `analyzer`, `alert_system`, and `report_generator` makes the code easier to test, debug, and maintain. It's an industry standard for writing scalable Python applications."

**7. How would you scale this application?**
*Answer:* "To scale, I would integrate a database like PostgreSQL instead of saving to CSVs. I could also wrap the `main.py` execution in a cron job or an Airflow DAG to run automatically every hour, and integrate an email/SMS API (like Twilio or SendGrid) to send alerts directly to users."

**8. What was the most challenging part of this project?**
*Answer:* "Parsing nested JSON structures can be tricky. Extracting the list of forecast days from within each city object required careful iteration and dictionary access methods (`.get()`) to avoid KeyErrors if data was missing."

**9. How do you handle exceptions or missing data in your app?**
*Answer:* "I use `.get()` instead of direct dictionary bracket notation when parsing JSON, which returns `None` instead of throwing an error if a key is missing. I also added checks to return empty DataFrames if data fails to load, preventing the app from crashing down the pipeline."

**10. Could this project be useful for a specific industry?**
*Answer:* "Absolutely. For logistics, this script could be adapted to query cities along a delivery route. If a 'Storm' alert is generated for a city on the route, the system could automatically flag the shipment for rerouting or delay notifications."
