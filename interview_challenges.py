"""
API Integration Interview Challenges

Complete each part in order. Each part builds on the previous one.
You have 60 minutes total (15 minutes per part).

Before starting, make sure the mock server is running:
python mock_server.py

Base URL: http://localhost:8000
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000"

# ============================================================================
# PART 1: Basic API Interaction (15 minutes)
# ============================================================================

def part1_basic_requests():
    """
    PART 1: Implement basic CRUD operations
    
    Tasks:
    1. Fetch all users and print their names and emails
    2. Create a new user with name "Jane Doe" and email "jane@example.com"
    3. Update the newly created user's name to "Jane Smith"
    4. Delete the user you just created
    
    Expected output format:
    - Print user info in a readable format
    - Handle and print any errors that occur
    - Return the ID of the created user for verification
    """
    print("=== PART 1: Basic API Requests ===")
    
    # TODO: Implement your solution here
    # Hint: Use requests.get(), requests.post(), requests.put(), requests.delete()
    
    pass


# ============================================================================
# PART 2: Data Processing and Filtering (15 minutes) 
# ============================================================================

def part2_data_processing():
    """
    PART 2: Process and analyze order data
    
    Tasks:
    1. Fetch all orders and users
    2. Calculate total revenue by user (sum of price * quantity for each user's orders)
    3. Find the user with the highest total order value
    4. Create a summary report showing:
       - Total number of orders
       - Average order value
       - User with most orders
       - User with highest total spending
    
    Return the summary as a dictionary
    """
    print("=== PART 2: Data Processing ===")
    
    # TODO: Implement your solution here
    # You'll need to join user and order data
    
    pass

# ============================================================================
# PART 3: Error Handling and Validation (15 minutes)
# ============================================================================

def part3_error_handling():
    """
    PART 3: Robust API interactions with proper error handling
    
    Tasks:
    1. Create a function that safely creates an order with validation:
       - Check if user exists before creating order
       - Validate that price is positive and quantity > 0
       - Handle API errors gracefully
    2. Create orders for user_id=1 with these test cases:
       - Valid order: product="Tablet", quantity=1, price=299.99
       - Invalid user: user_id=999, product="Phone", quantity=1, price=599.99
       - Invalid data: user_id=1, product="", quantity=-1, price=-50
    3. Update order status for existing orders:
       - Change order ID 2 status to "processing" 
       - Try to change order ID 999 status to "shipped" (should fail)
       - Try to change order ID 1 status to "invalid_status" (should fail)
    
    Return a list of results for each operation (success/failure with details)
    """
    print("=== PART 3: Error Handling ===")
    
    # TODO: Implement your solution here
    # Focus on proper exception handling and validation
    
    pass  



            

# ============================================================================
# PART 4: Advanced Integration (15 minutes)
# ============================================================================

def part4_advanced_integration():
    """
    PART 4: Complex workflow integration
    
    Tasks:
    1. Create a complete order processing workflow:
       - Create a new user "Mike Wilson" with email "mike@example.com"
       - Create 3 orders for this user with different products
       - Update all orders to "processing" status
       - Generate an analytics report for the date range covering these orders
    
    2. Implement a bulk order status update function that:
       - Takes a list of order IDs and a target status
       - Updates all orders to the new status
       - Returns success/failure count and any errors
    
    3. Create a user dashboard function that returns:
       - User information
       - All orders for the user
       - Total spent by the user
       - User's order history summary (count by status)
    
    Return a comprehensive summary of all operations performed
    """
    print("=== PART 4: Advanced Integration ===")
    
    # TODO: Implement your solution here
    # This should demonstrate complex API orchestration
    
    pass

    
    
# ============================================================================
# Test Runner
# ============================================================================

def run_interview():
    """
    Run all interview parts in sequence.
    Uncomment each part as you complete it.
    """
    print("Starting API Integration Interview Practice")
    print("=" * 50)
    
    try:
        # Test server connection
        response = requests.get(f"{BASE_URL}/users")
        if response.status_code != 200:
            print("ERROR: Cannot connect to mock server. Make sure it's running!")
            return
        
        # Part 1
        print("\nStarting Part 1...")
        part1_result = part1_basic_requests()
        
        # Uncomment as you complete each part:
        print("\nStarting Part 2...")
        part2_result = part2_data_processing()
        
        print("\nStarting Part 3...")
        part3_result = part3_error_handling()
        
        print("\nStarting Part 4...")
        part4_result = part4_advanced_integration()
        
        print("\n" + "=" * 50)
        print("Interview practice completed!")
        
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to the mock server.")
        print("Please start the server first: python mock_server.py")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    run_interview()
