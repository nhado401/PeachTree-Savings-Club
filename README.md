# Peachtree Savings Club Dashboard

This is a Streamlit-based dashboard for Peachtree Savings Club, providing insights into sales, inventory, and membership data.

## Features

- 📊 Interactive dashboard with multiple views
- 📈 Sales trends and analytics
- 🏪 Store performance metrics
- 📦 Product and category analysis
- 📊 Various reports including manufacturer and category reports

## Getting Started

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Installation

1. Clone the repository
2. Navigate to the project directory
3. Install the required packages:

```bash
pip install -r requirements.txt
```

### Running the Dashboard

To start the dashboard, run:

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your default web browser at `http://localhost:8501`

## Project Structure

```
peachtree_savings/
├── dashboard/          # Dashboard application
│   └── app.py         # Main dashboard application
├── data/              # Data files
│   ├── processed/     # Processed data files
│   ├── raw/           # Raw data files
│   └── sql/           # SQL query files
├── database/          # Database schema and migrations
├── reports/           # Report generation code
└── scripts/           # ETL and utility scripts
```

## Data

The dashboard currently uses mock data that's generated on-the-fly. In a production environment, this would be connected to a database.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
