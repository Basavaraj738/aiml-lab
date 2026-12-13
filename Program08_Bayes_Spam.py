# Program 8: Bayes theorem - Email Spam Detection
import re
import pandas as pd

df = pd.read_csv("email_spam_Q8.csv")            # label (spam/ham), text
words = (input("Keywords (comma separated): ") or "offer,winner,free").split(",")
mail = (input("Email text: ") or "You are a winner, claim your free offer").lower()

spam, ham = df[df.label == "spam"], df[df.label == "ham"]
p_spam = len(spam) / len(df)                     # prior P(spam)
p_ham = 1 - p_spam
print(f"Emails = {len(df)}   P(spam) = {p_spam:.3f}   P(ham) = {p_ham:.3f}")

def likelihood(data, w):                         # P(word | class), +1 smoothing
    has = data.text.str.lower().str.contains(rf"\b{w}\b").sum()
    return (has + 1) / (len(data) + 2)

num_spam, num_ham = p_spam, p_ham
for w in words:
    if re.search(rf"\b{w}\b", mail):             # use only the words found in the email
        ps, ph = likelihood(spam, w), likelihood(ham, w)
        print(f"'{w}' found: P(w|spam) = {ps:.3f}    P(w|ham) = {ph:.3f}")
        num_spam *= ps
        num_ham *= ph

posterior = num_spam / (num_spam + num_ham)      # Bayes theorem
print(f"P(spam | email) = {posterior:.4f}")
print("Result:", "SPAM" if posterior > 0.5 else "NOT SPAM")
