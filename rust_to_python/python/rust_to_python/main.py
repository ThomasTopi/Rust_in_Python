import time
import rust_to_python

def python_counter():
    total = 0

    for i in range(10000000):
        total += i

    return total

def main():

    print("\nSimple Generator sum to 10 000 000 in Python and Rust.")
    
    start_py = time.perf_counter()
    python_counter()
    end_py = time.perf_counter()
    total_py = end_py - start_py

    print(f"Python: Time = {total_py :.8f} seconds.")

    start_rust = time.perf_counter()
    rust_to_python.rust_counter()
    end_rust = time.perf_counter()
    total_rust = end_rust - start_rust

    print(f"Rust: Time = {total_rust :.8f} seconds.")

    
    print(f"Rust is {int((total_py)/(total_rust))}x faster than Python.\n")

if __name__ == "__main__":
    main()