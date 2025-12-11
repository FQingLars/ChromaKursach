import time
from add_and_query_auto import *

if __name__ == "__main__":
    start_time = time.time()
    result = query_data("Бескаркасная мебель", results=2)
    end_time = time.time()
    print(f"Result: {result["ids"]}")
    print(f"Time: {end_time - start_time}")