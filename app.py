"""
Web application for Multi-Agent Tourism System using Streamlit
"""
import streamlit as st
from tourism_agent import TourismAgent

# Page configuration
st.set_page_config(
    page_title="Multi-Agent Tourism System",
    page_icon="🌍",
    layout="wide"
)

# Title and description
st.title("🌍 Multi-Agent Tourism System")
st.markdown("""
This system provides weather forecasts and tourist attraction recommendations for any place you want to visit.
""")

# Initialize the agent
if 'agent' not in st.session_state:
    st.session_state.agent = TourismAgent()

# Input form
with st.form("tourism_form"):
    place_name = st.text_input(
        "📍 Enter a place name",
        placeholder="e.g., Paris, New York, Tokyo, London...",
        help="Enter the name of any city or place you want to visit"
    )
    
    submitted = st.form_submit_button("🔍 Get Tourism Information", use_container_width=True)

# Process the query when form is submitted
if submitted:
    if place_name.strip():
        with st.spinner(f"🔍 Searching for information about {place_name}..."):
            result = st.session_state.agent.process_query(place_name.strip())
        
        if result.get("success"):
            # Display place information
            col1, col2 = st.columns(2)
            with col1:
                st.success(f"✅ Found: **{result['place']}**")
            with col2:
                st.info(f"📍 Coordinates: {result['coordinates']['latitude']:.4f}, {result['coordinates']['longitude']:.4f}")
            
            st.divider()
            
            # Weather Information Section
            st.header("🌤️ Weather Information")
            weather_data = result["weather"]
            if weather_data.get("success"):
                weather_info = weather_data["data"]
                current = weather_info["current"]
                forecast = weather_info["forecast"]
                
                # Current weather
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Temperature", f"{current['temperature']}°C")
                with col2:
                    st.metric("Wind Speed", f"{current['wind_speed']} km/h")
                with col3:
                    # Weather code descriptions
                    weather_descriptions = {
                        0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy",
                        3: "Overcast", 45: "Foggy", 48: "Depositing rime fog",
                        51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
                        61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
                        71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
                        80: "Slight rain showers", 81: "Moderate rain showers", 82: "Violent rain showers",
                        85: "Slight snow showers", 86: "Heavy snow showers",
                        95: "Thunderstorm", 96: "Thunderstorm with slight hail", 99: "Thunderstorm with heavy hail"
                    }
                    condition = weather_descriptions.get(current["weather_code"], "Unknown")
                    st.metric("Condition", condition)
                
                # 7-Day Forecast
                st.subheader("📅 7-Day Forecast")
                dates = forecast["dates"][:7]
                max_temps = forecast["max_temperatures"][:7]
                min_temps = forecast["min_temperatures"][:7]
                codes = forecast["weather_codes"][:7]
                
                forecast_data = []
                for i in range(min(len(dates), 7)):
                    forecast_data.append({
                        "Date": dates[i],
                        "Min Temp (°C)": min_temps[i],
                        "Max Temp (°C)": max_temps[i],
                        "Condition": weather_descriptions.get(codes[i], "Unknown")
                    })
                
                st.dataframe(forecast_data, use_container_width=True, hide_index=True)
            else:
                st.error(f"❌ Weather information unavailable: {weather_data.get('error', 'Unknown error')}")
            
            st.divider()
            
            # Tourist Attractions Section
            st.header("🏛️ Tourist Attractions")
            places_data = result["attractions"]
            if places_data.get("success"):
                attractions = places_data["data"]
                if attractions:
                    for i, attraction in enumerate(attractions, 1):
                        with st.expander(f"{i}. {attraction['name']} - {attraction['type']}"):
                            if attraction.get('description'):
                                st.write(f"**Description:** {attraction['description']}")
                            if attraction.get('address'):
                                st.write(f"**Address:** {attraction['address']}")
                            if attraction.get('website'):
                                st.write(f"**Website:** {attraction['website']}")
                else:
                    st.info("No tourist attractions found for this location.")
            else:
                st.error(f"❌ Tourist attractions information unavailable: {places_data.get('error', 'Unknown error')}")
        else:
            st.error(f"❌ {result.get('error', 'An error occurred while processing your request.')}")
    else:
        st.warning("⚠️ Please enter a valid place name.")

# Sidebar with information
with st.sidebar:
    st.header("ℹ️ About")
    st.markdown("""
    This Multi-Agent Tourism System uses:
    - **Weather Agent**: Open-Meteo API
    - **Places Agent**: Nominatim & Overpass APIs
    
    Enter any place name to get:
    - Current weather conditions
    - 7-day weather forecast
    - Up to 5 tourist attractions
    """)
    
    st.divider()
    
    st.header("📝 Example Places")
    st.markdown("Try these places:")
    example_places = ["Paris", "New York", "Tokyo", "London", "Rome", "Dubai"]
    for place in example_places:
        st.markdown(f"- {place}")

