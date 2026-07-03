import time # time module is used for time-related functions
import random

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "She sells seashells by the seashore.",
    "How much wood would a woodchuck chuck if a woodchuck could chuck wood?",
]

def measure_accuracy(user_input, test_sentence):
    correct_chars = sum(1 for a, b in zip(user_input, test_sentence) if a == b)
    accuracy = (correct_chars / len(test_sentence)) * 100 if test_sentence else 0
    return accuracy 


def typing_test():
    test_sentence = random.choice(sentences) # randomly select a sentence for the test
    print("Type the following sentence as fast as you can:")
    print(test_sentence)
    input("Press Enter to start...")
    start_time = time.time() # record the start time    
    User_input = input("\nStart typing:\n ") # get user input
    end_time = time.time() # record the end time    
    time_taken = end_time - start_time # calculate time taken
    words_count= len(test_sentence.split(" ")) # count the number of words typed

    print("results:")
    print(f"Time taken: {time_taken} seconds")
    print(f"Words typed: {words_count}")
    print(f"Typing speed: {words_count / time_taken / 60:.2f} words per minute")
    accuracy = measure_accuracy(User_input, test_sentence) # calculate accuracy
    print(f"Accuracy: {accuracy:.2f}%")
typing_test()