import random
import time


class Question:  #Class representing a single quiz question.
    def __init__(self, text, options, correct_answer):
        self.text=text
        self.options=options  # Dictionary: {'A': '...', 'B': '...'}
        self.correct_answer=correct_answer.upper()
    def check_answer(self, user_answer):
        return user_answer.upper()==self.correct_answer

class TestBank:  #Class that stores the question bank and shuffles questions by difficulty level.
    def __init__(self):
        self.bank={
            "beginner": self._load_beginner_questions(),
            "intermediate": self._load_intermediate_questions(),
            "advanced": self._load_advanced_questions(),
        }

    def _load_beginner_questions(self):
        return [
            Question(
                "Which line correctly declares a variable in Python?",
                {"A": "int x = 5", "B": "x = 5", "C": "var x = 5", "D": "let x = 5"},
                "B",
            ),
            Question(
                "Which brackets are used to create a list?",
                {"A": "{}", "B": "()", "C": "[]", "D": "<>"},
                "C",
            ),
            Question(
                "Which function prints output to the screen?",
                {"A": "echo()", "B": "console.log()", "C": "print()", "D": "printf()"},
                "C",
            ),
            Question(
                "Which symbol starts a comment in Python?",
                {"A": "//", "B": "/*", "C": "#", "D": "--"},
                "C",
            ),
            Question(
                "What does len('Python') return?",
                {"A": "5", "B": "6", "C": "7", "D": "Error"},
                "B",
            ),
            Question(
                "Which data type is immutable?",
                {"A": "list", "B": "dict", "C": "set", "D": "tuple"},
                "D",
            ),
            Question(
                "What is the result of the expression 2 ** 3?",
                {"A": "6", "B": "8", "C": "9", "D": "5"},
                "B",
            ),
            Question(
                "Which function gets input from the user?",
                {"A": "scan()", "B": "get()", "C": "input()", "D": "read()"},
                "C",
            ),
            Question(
                "How are dictionary elements stored?",
                {
                    "A": "Index-Value",
                    "B": "Key-Value",
                    "C": "Value only",
                    "D": "Ordered list",
                },
                "B",
            ),
            Question(
                "Which keyword exits a loop early?",
                {"A": "stop", "B": "exit", "C": "break", "D": "continue"},
                "C",
            ),
        ]

    def _load_intermediate_questions(self):
        return [
            Question(
                "What is the class constructor named in Python?",
                {"A": "__start__", "B": "__init__", "C": "__main__", "D": "__create__"},
                "B",
            ),
            Question(
                "Which line shows a valid list comprehension?",
                {
                    "A": "[x for x in range(5)]",
                    "B": "(x for x in range(5))",
                    "C": "{x: for x in range(5)}",
                    "D": "list(x in range(5))",
                },
                "A",
            ),
            Question(
                "Which block is used to catch exceptions?",
                {
                    "A": "try / catch",
                    "B": "do / except",
                    "C": "try / except",
                    "D": "check / error",
                },
                "C",
            ),
            Question(
                "What is a lambda function?",
                {
                    "A": "A recursive function",
                    "B": "An anonymous one-line function",
                    "C": "A class method",
                    "D": "An external library",
                },
                "B",
            ),
            Question(
                "What is the main characteristic of a set?",
                {
                    "A": "Does not store duplicate elements",
                    "B": "Accessed by index",
                    "C": "Stores numbers only",
                    "D": "Immutable",
                },
                "A",
            ),
            Question(
                "What does *args represent?",
                {
                    "A": "Keyword arguments",
                    "B": "Variable positional arguments",
                    "C": "A pointer address",
                    "D": "Multiplication",
                },
                "B",
            ),
            Question(
                "Which keyword is used to close a file automatically?",
                {"A": "using", "B": "open", "C": "with", "D": "close"},
                "C",
            ),
            Question(
                "Which module works with random numbers?",
                {"A": "math", "B": "sys", "C": "random", "D": "os"},
                "C",
            ),
            Question(
                "How is inheritance written in Python?",
                {
                    "A": "class B extends A:",
                    "B": "class B(A):",
                    "C": "class B -> A:",
                    "D": "class B inherits A:",
                },
                "B",
            ),
            Question(
                "How does dict.get('key') differ from dict['key']?",
                {
                    "A": "It is faster",
                    "B": "It does not raise an error if the key is missing (returns None)",
                    "C": "It deletes the value",
                    "D": "There is no difference",
                },
                "B",
            ),
        ]

    def _load_advanced_questions(self):
        return [
            Question(
                "What does the 'yield' keyword do in a function?",
                {
                    "A": "Terminates the program immediately",
                    "B": "Turns the function into a generator that pauses and resumes state",
                    "C": "Returns multiple values as a tuple",
                    "D": "Creates a new thread",
                },
                "B",
            ),
            Question(
                "What is the purpose of Python's Global Interpreter Lock (GIL)?",
                {
                    "A": "Encrypts Python bytecode",
                    "B": "Prevents multiple native threads from executing Python bytecode simultaneously",
                    "C": "Locks global variables from being modified",
                    "D": "Manages database connections",
                },
                "B",
            ),
            Question(
                "Which dunder methods must a class implement to work as a context manager?",
                {
                    "A": "__open__ and __close__",
                    "B": "__start__ and __stop__",
                    "C": "__enter__ and __exit__",
                    "D": "__init__ and __del__",
                },
                "C",
            ),
            Question(
                "What is the main benefit of defining __slots__ in a class?",
                {
                    "A": "Allows multiple inheritance",
                    "B": "Reduces memory usage by preventing per-instance __dict__ creation",
                    "C": "Makes all attributes read-only",
                    "D": "Enables automatic JSON serialization",
                },
                "B",
            ),
            Question(
                "What does the @functools.wraps decorator do?",
                {
                    "A": "Caches the return value of a function",
                    "B": "Preserves the wrapped function's metadata (like __name__ and __doc__)",
                    "C": "Converts a synchronous function into an async one",
                    "D": "Catches and logs all exceptions",
                },
                "B",
            ),
            Question(
                "What is the difference between copy.copy() and copy.deepcopy()?",
                {
                    "A": "deepcopy() only works on dictionaries",
                    "B": "copy() creates a shallow copy; deepcopy() recursively copies nested objects",
                    "C": "copy() is deprecated in Python 3",
                    "D": "There is no difference for mutable objects",
                },
                "B",
            ),
            Question(
                "What is a metaclass in Python?",
                {
                    "A": "A class that cannot be instantiated",
                    "B": "A class whose instances are classes themselves",
                    "C": "A class with only static methods",
                    "D": "A built-in debugging tool",
                },
                "B",
            ),
            Question(
                "Which algorithm does Python 3 use for Method Resolution Order (MRO)?",
                {
                    "A": "Depth-First Search",
                    "B": "Breadth-First Search",
                    "C": "C3 Linearization",
                    "D": "Binary Search",
                },
                "C",
            ),
            Question(
                "What does the 'await' keyword do inside an 'async def' function?",
                {
                    "A": "Blocks the entire OS process until finished",
                    "B": "Suspends coroutine execution until the awaited object completes",
                    "C": "Spawns a new CPU core",
                    "D": "Delays execution by 1 second",
                },
                "B",
            ),
            Question(
                "What is a descriptor in Python?",
                {
                    "A": "A docstring at the top of a module",
                    "B": "An object implementing __get__, __set__, or __delete__ to customize attribute access",
                    "C": "A type hint annotation",
                    "D": "A file path object",
                },
                "B",
            ),
        ]

    def get_available_levels(self):
        return list(self.bank.keys())
    
    def get_randomized_test(self, level):
        level=level.lower()
        if level not in self.bank:
            return None

        questions=self.bank[level].copy()
        random.shuffle(questions)
        return questions

    def add_question(self, level, question):
        level=level.lower()
        if level not in self.bank:
            self.bank[level]=[]
        self.bank[level].append(question)

class QuizSession:    #Class managing the user's quiz session, timer, and results
    def __init__(self, user_name, level, questions):
        self.user_name=user_name
        self.level=level
        self.questions=questions
        self.score=0
        self.user_answers=[]
        self.total_time=0

    def start(self):
        print(f"\n--- {self.user_name}, the '{self.level.upper()}' quiz has started! ---")
        print("Note: Enter an option letter (A, B, C, or D).\n")

        start_time=time.time()
        for index, question in enumerate(self.questions, start=1):
            q_start = time.time()
            print(f"Question {index}/{len(self.questions)}: {question.text}")
            for key, value in question.options.items():
                print(f"   {key}) {value}")

            while True:
                answer=input("Your answer: ").strip().upper()
                if answer in question.options:
                    break
                else:
                    print("❌ Invalid option! Please enter A, B, C, or D.")

            q_time=round(time.time() - q_start, 1)
            is_correct=question.check_answer(answer)
            if is_correct:
                self.score+=1

            self.user_answers.append({
                "question": question.text,
                "user_ans": answer,
                "correct_ans": question.correct_answer,
                "is_correct": is_correct,
                "time_taken": q_time,
            })
            print(f"⏱ Time: {q_time}s")
            print("-" * 40)

        self.total_time=round(time.time() - start_time, 1)
        self.show_results()

        return {
            "user_name": self.user_name,
            "level": self.level,
            "score": self.score,
            "total": len(self.questions),
            "percentage": round((self.score / len(self.questions)) * 100, 1),
            "time": self.total_time,
        }

    def show_results(self):
        total=len(self.questions)
        percentage=(self.score / total) * 100
        print("\n" + "=" * 50)
        print(f"QUIZ FINISHED! User: {self.user_name}")
        print(f"Level: {self.level.capitalize()}")
        print(f"Total score: {self.score} out of {total} ({percentage:.1f}%)")
        print(f"Total time: {self.total_time} seconds")
        print("=" * 50)

        print("\nDetailed breakdown:")
        for i, item in enumerate(self.user_answers, start=1):
            status = "✅ Correct" if item["is_correct"] else f"❌ Incorrect (Correct answer: {item['correct_ans']})"
            print(f"{i}. {item['question']}")
            print(f"   Your answer: {item['user_ans']} | {status} | Time: {item['time_taken']}s")


def add_new_question(bank):
    print("\n--- ADD A NEW QUESTION ---")
    print("(Type 'cancel' at any step to return to the Main Menu)")

    levels_str=", ".join(bank.get_available_levels())
    level=input(f"Enter level ({levels_str}): ").strip().lower()
    if level=="cancel":
        print("🚫 Adding question cancelled.")
        return
    if not level:
        print("❌ Level cannot be empty.")
        return

    text=input("Enter question text: ").strip()
    if text.lower()=="cancel":
        print("🚫 Adding question cancelled.")
        return
    if not text:
        print("❌ Question text cannot be empty.")
        return

    options={}
    for letter in ["A", "B", "C", "D"]:
        while True:
            val=input(f"Option {letter}: ").strip()
            if val.lower()=="cancel":
                print("🚫 Adding question cancelled.")
                return
            if val:
                options[letter] = val
                break
            print("❌ Option cannot be empty! (or type 'cancel' to exit)")

    while True:
        correct=input("Correct answer (A, B, C, or D): ").strip().upper()
        if correct=="CANCEL":
            print("🚫 Adding question cancelled.")
            return
        if correct in options:
            break
        print("❌ Please enter A, B, C, or D (or type 'cancel' to exit).")

    new_q=Question(text, options, correct)
    bank.add_question(level, new_q)
    print(f"✅ New question added to '{level}' level!")


def show_history(history):
    if not history:
        print("\nNo quiz results yet.")
        return

    print("\n" + "=" * 60)
    print("RESULTS HISTORY")
    print("=" * 60)
    for i, item in enumerate(history, start=1):
        print(
            f"{i}. {item['user_name']} | Level: {item['level']} | "
            f"Score: {item['score']}/{item['total']} ({item['percentage']}%) | "
            f"Time: {item['time']}s"
        )
    print("=" * 60)


# --- Program entry point ---
def main():
    bank=TestBank()
    results_history=[]

    print("=== WELCOME TO THE PYTHON TEST BANK PROGRAM ===")

    while True:
        user_name=input("Please enter your name: ").strip()
        if user_name:
            break
        else:
            print("❌ Name cannot be empty! Please try again.")

    while True:
        print(f"\n--- MAIN MENU ({user_name}) ---")
        print("1. Start Quiz")
        print("2. View Results History")
        print("3. Add New Question")
        print("4. Change User")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice=="1":
            levels_str=", ".join(bank.get_available_levels())
            chosen_level=input(f"Choose a level ({levels_str}): ").strip().lower()
            questions=bank.get_randomized_test(chosen_level)

            if questions:
                session=QuizSession(user_name, chosen_level, questions)
                result=session.start()
                results_history.append(result)
            else:
                print(f"❌ Level not found! Please choose from: {levels_str}.")

        elif choice=="2":
            show_history(results_history)

        elif choice=="3":
            add_new_question(bank)

        elif choice=="4":
            new_name=input("Enter new name: ").strip()
            if new_name:
                user_name=new_name
                print(f"✅ User changed to {user_name}.")

        elif choice=="5":
            print(f"Goodbye, {user_name}!")
            break

        else:
            print("❌ Invalid choice! Please enter a number from 1 to 5.")


if __name__=="__main__":
    main()
