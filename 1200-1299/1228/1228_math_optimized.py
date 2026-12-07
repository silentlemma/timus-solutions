import os
import sys

READ_CHUNK = 65536
SPACE = 32


def integers():
    pending = b""
    while True:
        block = os.read(0, READ_CHUNK)
        if not block:
            break
        data = pending + block
        words = data.split()
        if data[-1] > SPACE:
            # A digit-ending block may split its final token; defer it.
            pending = words.pop()
        else:
            pending = b""
        for word in words:
            yield int(word)
    if pending:
        yield int(pending)


tokens = integers()
count, previous = next(tokens), next(tokens)
answers = []
for _ in range(count):
    stride = next(tokens)
    answers.append(str(previous // stride - 1))
    previous = stride
print(" ".join(answers))

# Finish the answer before avoiding interpreter teardown on the judge.
sys.stdout.flush()
os._exit(0)
