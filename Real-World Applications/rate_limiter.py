"""
Real-world use:
Sliding Window + Deque → API rate limiting.

We keep request timestamps inside the current time window.
Old requests leave from the front, and new requests enter
from the back.

TIME
0        1  3  4     7  9
         ●  ●  ●     ●  ●
         └──── 10 sec ────┘

         
TIME
0  1        3  4     7  9  11
   ✕        ●  ●     ●  ●   ●
   ↑
 leaves window

Time moves →
┌──────────────────────────┐
│   current 10-sec window  │
└──────────────────────────┘

oldest                      newest
  ↓                            ↓
popleft()                  append()
"""

from collections import deque


requests = deque()
WINDOW = 10
LIMIT = 5


def allow_request(timestamp):
    # Remove requests outside the current 10-second window
    while requests and timestamp - requests[0] >= WINDOW:
        requests.popleft()

    if len(requests) >= LIMIT:
        return False

    requests.append(timestamp)
    return True


print(allow_request(1))   # True
print(allow_request(3))   # True
print(allow_request(4))   # True
print(allow_request(7))   # True
print(allow_request(9))   # True

print(allow_request(9))   # False