import time
import ctypes
import os

# Load the compiled library
# Use an absolute path if they aren't in the same directory
# Be sure to use an r in front of the file path string (e.g.: r"C:\path\to\code.dll") so that Python understands
lib_path = os.path.abspath(r"C:\Users\mikec\Visual Studio Code\Python Code\odin\odincode.dll")
odin_lib = ctypes.CDLL(lib_path)
# odin_lib = ctypes.CDLL(lib_name)

# OPTIONAL BUT RECOMMENDED: Tell Python the types.
# Odin 'int' is usually 64-bit on modern machines, so we use c_longlong.
odin_lib.sum_squares.argtypes = [ctypes.c_longlong]
odin_lib.sum_squares.restype = ctypes.c_longlong

def benchmark():
    N = 300_000

    # Python benchmark
    start = time.perf_counter()
    result_py = sum(i * i for i in range(N))
    end = time.perf_counter()
    print(f"Python result={result_py}, time={end - start:.4f} seconds")

    # Odin benchmark
    start = time.perf_counter()
    result_odin = odin_lib.sum_squares(N)
    end = time.perf_counter()
    print(f"Odin result={result_odin}, time={end - start:.4f} seconds")

if __name__ == "__main__":
    benchmark()

# OutPUT:
# Python result=2666646666700000, time=0.0155 seconds
# Odin result=2666646666700000, time=0.0000 seconds