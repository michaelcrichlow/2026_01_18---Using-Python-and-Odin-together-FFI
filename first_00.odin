package test

import "core:fmt"
print :: fmt.println

// 1. @(export) marks this function to be visible in the compiled DLL/Shared Object.
// 2. proc "c" tells Odin to use the C Calling Convention (cdecl).
//    Python's ctypes expects this standard "C" interface, not Odin's internal one.
@(export)
sum_squares :: proc "c" (n: int) -> int {
    total := 0
    for i in 0..<n {
        total += i * i
    }
    return total
}

// type into terminal:
// odin build . -build-mode:shared -out:odincode.dll -o:speed