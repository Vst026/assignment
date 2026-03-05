import random

class TuringTest:

    def __init__(self):
        self.questions = [
            "What is your favorite color?",
            "What do you like to do in your free time?",
            "Tell me a joke.",
            "What is 2 + 2?",
            "Why do people sleep?"
        ]

    def run_test(self):

        score = 0

        print("TURING TEST STARTED")
        print("Answer the following questions.\n")

        for q in self.questions:

            print("Judge:", q)
            answer = input("Participant: ")

            # simple human-like response check
            if len(answer.split()) > 2:
                score += 1

        if score >= 3:
            print("\nResult: Participant behaves like a HUMAN")
        else:
            print("\nResult: Participant behaves like a MACHINE")


test = TuringTest()
test.run_test()