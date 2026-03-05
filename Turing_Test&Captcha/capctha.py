import random
import string

class CaptchaSystem:

    def __init__(self, length=5):
        self.length = length

    def generate_captcha(self):
        characters = string.ascii_letters + string.digits
        captcha = ''.join(random.choice(characters) for _ in range(self.length))
        return captcha

    def verify_captcha(self, generated, user_input):
        return generated == user_input


def main():

    captcha_system = CaptchaSystem()

    captcha = captcha_system.generate_captcha()

    print("CAPTCHA:", captcha)

    user_input = input("Enter CAPTCHA: ")

    if captcha_system.verify_captcha(captcha, user_input):
        print("Access Granted (Human Verified)")
    else:
        print("Access Denied (Verification Failed)")


if __name__ == "__main__":
    main()