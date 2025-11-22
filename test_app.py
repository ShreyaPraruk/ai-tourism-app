"""
Quick test script to verify the tourism system works
"""
from tourism_agent import TourismAgent

def test_paris():
    """Test with Paris"""
    print("Testing with 'Paris'...")
    agent = TourismAgent()
    result = agent.process_query("Paris")
    
    if result.get("success"):
        print("[SUCCESS] Paris found!")
        print(f"   Place: {result['place']}")
        print(f"   Weather data: {'OK' if result['weather'].get('success') else 'FAILED'}")
        print(f"   Attractions found: {len(result['attractions'].get('data', []))}")
    else:
        print(f"[FAILED] {result.get('error')}")
    print()

def test_invalid_place():
    """Test with invalid place"""
    print("Testing with invalid place 'Xyzabc123'...")
    agent = TourismAgent()
    result = agent.process_query("Xyzabc123")
    
    if not result.get("success"):
        print("[SUCCESS] Error handling works correctly!")
        print(f"   Error message: {result.get('error')}")
    else:
        print("[FAILED] Should have returned an error")
    print()

if __name__ == "__main__":
    import sys
    import io
    
    # Fix encoding for Windows
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    print("=" * 60)
    print("Testing Multi-Agent Tourism System")
    print("=" * 60)
    print()
    
    test_paris()
    test_invalid_place()
    
    print("=" * 60)
    print("Test completed!")
    print("=" * 60)

