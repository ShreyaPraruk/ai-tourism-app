"""
Main application for Multi-Agent Tourism System
"""
from tourism_agent import TourismAgent
import sys


def main():
    """Main application entry point"""
    print("=" * 60)
    print("🌍 Multi-Agent Tourism System")
    print("=" * 60)
    print("\nThis system provides weather forecasts and tourist attraction")
    print("recommendations for any place you want to visit.\n")
    print("Enter a place name (e.g., 'Paris', 'New York', 'Tokyo')")
    print("Type 'quit' or 'exit' to stop.\n")
    print("=" * 60 + "\n")
    
    agent = TourismAgent()
    
    while True:
        try:
            # Get user input
            place_name = input("📍 Enter a place name: ").strip()
            
            if not place_name:
                print("Please enter a valid place name.\n")
                continue
            
            if place_name.lower() in ['quit', 'exit', 'q']:
                print("\nThank you for using the Tourism System! 👋")
                break
            
            print(f"\n🔍 Searching for information about {place_name}...\n")
            
            # Process the query
            result = agent.process_query(place_name)
            
            # Display results
            formatted_response = agent.format_response(result)
            print(formatted_response)
            print()
            
        except KeyboardInterrupt:
            print("\n\nThank you for using the Tourism System! 👋")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ An unexpected error occurred: {str(e)}\n")
            print("Please try again.\n")


if __name__ == "__main__":
    main()

