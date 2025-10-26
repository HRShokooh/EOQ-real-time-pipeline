# EOQ Real-Time Pipeline

This application provides real-time Economic Order Quantity (EOQ) analysis with ML-based demand prediction.

## Features
- Real-time EOQ calculations
- Machine Learning-based demand prediction
- Interactive data visualization
- Supabase integration for data storage
- Category-wise product analysis

## Setup and Installation

1. Clone the repository:
```bash
git clone https://github.com/HRShokooh/EOQ-real-time-pipeline.git
cd EOQ-real-time-pipeline
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
Create a `.env` file with:
```
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
```

4. Run locally:
```bash
streamlit run src/streamlit_app.py
```

## Data Structure

The application expects two main data sources:
- Products table: product information and pricing
- Orders table: historical order data with timestamps

## Deployment

This application is deployed on Streamlit Cloud. Visit [https://eoq-real-time-pipeline.streamlit.app](https://eoq-real-time-pipeline.streamlit.app) to see it in action.
