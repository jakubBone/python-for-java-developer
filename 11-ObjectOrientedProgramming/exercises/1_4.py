# A program that creates a social media profile, adds posts to it and displays its timeline.

class SocialMediaProfile:
    def __init__(self, username):
        self.username = username
        self.posts = []  # list of posts (strings)

    def add_post(self, content):
        self.posts.append(content)
        print(f"{self.username} added a new post: {content}")

    def display_timeline(self):
        print(f"Timeline of {self.username}:")
        # enumerate() - method used for automatically numbering elements iterating through a list in a for loop
        # starts from 1
        for number, post in enumerate(self.posts, start=1):
            print(f"{number}. {post}")

def main():
    user = SocialMediaProfile('johndoe')
    user.add_post("Hello, world!")
    user.add_post("Had a great day at the park!")
    user.add_post("What's up, Natalie? How are you?")
    user.display_timeline()

if __name__ == "__main__":
    main()
