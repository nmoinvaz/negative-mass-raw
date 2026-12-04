"""Dev starts around one known zero (offsets in Re, Im), for the basin measurement. Prints the --starts string.
usage: make_dev_starts.py lo|up"""
import sys
S6 = {'lo': complex(4.180442908036e-05, 3.96934436269914e-02), 'up': complex(1.360884921062253e-06, 0.2587111372965832)}
z = sys.argv[1]
offs = []
for d in (0.002, 0.004, 0.008, 0.016, 0.032, 0.064, 0.128):          # Im, both signs
    offs += [(0.0, d), (0.0, -d)]
for d in (0.002, 0.004, 0.008, 0.016):                                  # Re, positive only (grid has Re >= 0)
    offs += [(d, 0.0)]
for a, b in ((0.002, 0.004), (0.004, 0.008), (0.008, 0.016)):          # diagonals
    offs += [(a, b), (a, -b)]
out = []
for dr, di in offs:
    s = S6[z] + complex(dr, di)
    if s.imag < 0.005:                                                  # the region of interest starts at Im 0.01
        continue
    out.append(f"{s.real:.6e}{s.imag:+.6e}j")
print(';'.join(out))
