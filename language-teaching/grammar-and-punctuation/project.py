"""Python fundamentals: loops, functions, files, dictionaries."""
def word_count(text):
    counts = {}
    for w in text.lower().split():
        counts[w] = counts.get(w,0)+1
    return counts
print(word_count("data data science python data"))
print([n*n for n in range(1,11) if n%2==0])
