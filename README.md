# Customer Churn Analysis and Prediction

This project analyzes customer churn in a telecommunications company and develops predictive models to identify at-risk customers.  
The ultimate goal is to provide **actionable insights** and **recommendations** to reduce churn and improve customer retention.

## Objectives
- Analyze historical customer data
- Identify key factors that influence churn
- Build machine learning models to predict churn
- Evaluate model performance using standard metrics
- Provide insights to improve customer retention strategies

## Features

- Real-time stock price fetch (AAPL only).  
- Chart generation with matplotlib.  
- AI-generated captions & financial summaries with news context.  
- Auto hashtags.  
- Scheduled auto-posting every 6 hours, Mon–Fri.  
- Database logging for posted content.  

## Project Structure

- `telegram_bot.py` — Main bot logic and posting loop
- `ai_helper.py` — AI caption and summary generation
- `db_helper.py` — SQLite logging
- `logger.py` — Rotating file logger
- `config.py` — Loads environment variables
- `charts/` — (optional) Chart images
- `data/stock_bot.db` — SQLite database
- `logs/stock_bot.log` — Log file

## Installation Setup

1. **Clone the repository**  
   ```sh
   git clone https://github.com/seelneas/Automated-AI-Posting-Agent.git
   ```
2. **Create a virtual environment**
    ```sh
        python3 -m venv venv
        source venv/bin/activate # On Linux/macOS
        venv\Scripts\activate    # On Windows 
    ```
3. **Install dependencies**  
   ```sh
   pip install -r requirements.txt
   ```

4. **Add dataset**  
   Place your dataset inside the data/ directory.

4. **Run the pipeline from terminal**  
   ```sh
   python main.py
   ```

5. **Use the Jupyter Notebook**
    ```sh
        jupyter notebook notebooks/churn_analysis.ipynb
    ```

## Future Improvements

- Hyperparameter tuning (GridSearchCV, RandomizedSearchCV)
- Feature importance visualization
- Deploy model as an API (Flask/FastAPI)
- Dashboard (Streamlit/PowerBI) for insights

## Contribution
Pull requests are welcome! For major changes, open an issue first to discuss what you’d like to improve.