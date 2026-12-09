# day10.py — transcribed from Charan's work-laptop photo, Dec 8, 2026
# His own code, not new code. Copy to mftoai/pybasics/ on the PC laptop and push from there only.
code = " abc-123 "
clean = code.strip().upper().replace("-", "")
code1=[" abc-123 ","def 456"," GHI-789 ","jkl-012"," mno345 "]
clean1=[code1[0].strip().upper().replace("-", "")
        ,code1[1].upper().replace(" ", "")
        ,code1[2].strip().replace("-", "")
        ,code1[3].upper().replace("-", "")
        ,code1[4].upper().strip()
       ]
print(f"Before: '{code}'")
print(f"After: '{clean}'")
print(code1)
print(clean1)
