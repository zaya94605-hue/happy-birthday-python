import time

friend_name = "Friend" 

cake = """
          i   i   i   i   i
        |_|_|_|_|
       |                     |
     |  Happy Birthday!    |
       |_____|
    =================================
"""

messages = [
    f"🎉🎂 Happy Birthday, {friend_name}! 🎂🎉",
    cake,
    "✨ Wishing you joy, good health, and happiness all year long!",
    "🎁 Have an amazing birthday today!"
]

for line in messages:
    print(line)
    time.sleep(1)
