
topic = input("Enter video topic: ")

script = f"""
Welcome to AIVONEX LABS!

Today we are exploring {topic}.

INTRO:
Technology is changing the world.
Let's discover something amazing.

MAIN CONTENT:
1. Introduction to the topic.
2. How it works.
3. Important features.
4. Real-world applications.
5. Future possibilities.

CONCLUSION:
Thanks for watching AIVONEX LABS.
Subscribe for more AI and Technology videos!
"""

with open("video_script.txt", "w", encoding="utf-8") as file:
    file.write(script)

print("Your video script has been created!")
