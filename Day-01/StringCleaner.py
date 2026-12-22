import sys

if len(sys.argv)<2:
    print("Please enter a string")
else:    
    raw_message = sys.argv[1]
    cleaned_message = raw_message.strip().lower()
    print(f"Original: {repr(raw_message)}")
    print(f"Cleaned: {repr(cleaned_message)}")