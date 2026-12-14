def x(word,t, start, final):
    state = start
    for s in word:
        key = (state, s)
        if key not in t:
            return False
        state = t[key]
    return state in final
# For ex.
t = {
    (0, 'c'): 1,
    (0, 'a'): 0,
    (0, 't'): 0,
    (1, 'c'): 1,
    (1, 'a'): 2,
    (1, 't'): 0,
    (2, 'c'): 1,
    (2, 'a'): 0,
    (2, 't'): 3,
    (3, 'c'): 1,
    (3, 'a'): 0,
    (3, 't'): 0
}
start = 0
final = {3}
word = "ccatacat"
if x(word, t, start, final):
    print("Accepted")
else:
    print("Rejected")
