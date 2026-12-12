import sys
def calculate_discount(price, discount_percent):
    if price < 0 or not (0 <= discount_percent <= 100):
        raise ValueError("Invalid price or discount percentage")
    return price * (1 - discount_percent / 100)

def run_tests():
    print("Running automated checks...")

    result = calculate_discount(100, 20)
    assert result == 80.0, f"Expected 80.0, got {result}"
    result_zero = calculate_discount(50, 0)
    assert result_zero == 50.0, f"Expected 50.0, got {result_zero}"
    
    print("All tests passed successfully!")

if __name__ == "__main__":
    try:
        run_tests()
        sys.exit(0)
    except AssertionError as e:
        print(f"TEST FAILED: {e}", file=sys.stderr)
        sys.exit(1)