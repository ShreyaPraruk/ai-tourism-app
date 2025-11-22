# Multi-Agent Tourism System

A multi-agent AI system for tourism information that provides weather forecasts and tourist attraction recommendations for any place.

## Features

- **Weather Agent**: Fetches current and forecast weather data using Open-Meteo API
- **Places Agent**: Suggests up to 5 tourist attractions using Overpass API
- **Parent Tourism Agent**: Orchestrates the entire system and coordinates child agents
- **Error Handling**: Gracefully handles non-existent places

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables (optional, for OpenAI API):
```bash
export OPENAI_API_KEY=your_api_key_here
```

Or create a `.env` file:
```
OPENAI_API_KEY=your_api_key_here
```

## Usage

Run the main application:
```bash
python main.py
```

Then enter a place name when prompted.

## APIs Used

- **Open-Meteo API**: Weather forecasts
- **Nominatim API**: Geocoding (converting place names to coordinates)
- **Overpass API**: Tourist attractions and places of interest

