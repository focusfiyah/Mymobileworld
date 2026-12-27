"""False starts and repeats are left out of a talking cut (real stretches from the walking stick clip, 2026-12-27). No media. Prints TRIES_TEST_OK."""
import sys; from autocut import last_tries, norm
L = "Because Not only does it have a secondary handle to help with getting up from a seated position, but it also has a built-in alarm in case they need to call for help and an LED flashlight so they can see where they're walking at night."
A, B, C = "Because not only does this have a secondary handle to help getting up a receded position", "But it also has a built-in alarm in case they need to call for help", "and an LED flashlight so they can see where they're walking at nighttime"
def cut(*t, line=L): return [r["b"] for r in last_tries(line, [{"a": i, "b": i, "t": norm(x)} for i, x in enumerate(t)])[0]]
want = {"real clip": (cut("This.", A, "But I also have enough bullets.", B, "and an LED flashlight so they can...", C), [1, 3, 5]),
        "clean take untouched": (cut(A, B, C), [0, 1, 2]), "whole line twice: later wins": (cut(A, B, C, A, B, C), [3, 4, 5]),
        "gave up on the last try: full one stays": (cut(A, B, C, "and an LED flash"), [0, 1, 2]),
        "a word the line says twice": (cut("it is light", "it is strong", "it is yours", line="It is light, it is strong, it is yours"), [0, 1, 2])}
bad = [f"{k}: kept {g}, wanted {w}" for k, (g, w) in want.items() if g != w]
print("FAILED:\n- " + "\n- ".join(bad) if bad else "TRIES_TEST_OK"); sys.exit(bool(bad))
