# Internship Scam Shield

A beginner machine learning project in pure Python that checks whether an internship offer looks like a scam or looks genuine.

I built this because many internship offers ask students to pay registration fees, training charges, deposits, or onboarding amounts for certificates. This tool gives a risk warning with reasons, so a student can pause and verify before paying or sharing personal documents.

## What it does

Paste an internship offer. The program shows:

- Scam score and genuine score
- Scam chance, genuine chance, and confidence
- Prediction: HIGH RISK, MEDIUM RISK, or LOW RISK
- Danger signs found in the offer
- Good signs found in the offer
- Verification advice

You can check multiple offers in one run. Type `quit` to exit.

## How it works

1. Training data: 48 labelled examples, 24 scam and 24 genuine.
2. Text cleaning: lowercase, punctuation removal, and stop-word removal.
3. Word counting: scam words and genuine words are counted into dictionaries.
4. Smart phrases: important phrases get extra weight, such as `security deposit`, `onboarding amount`, `no fee`, `official email`, and `offer letter`.
5. Scoring: a new offer is scored against the training dictionaries and smart phrases.
6. Prediction: total scam score vs total genuine score decides the risk level.

This is a basic beginner ML classifier written as a simple Python program. It is not a neural network and not an advanced AI system.

## Sample output

```text
Training examples: 48
Test examples: 10
Accuracy: 10 / 10 = 100.0 %
Paste internship offer (or type quit): unpaid remote internship mentor project no fee
New offer: unpaid remote internship mentor project no fee
Scam score: 9
Genuine score: 42
Scam chance: 17.6 %
Genuine chance: 82.4 %
Confidence: 82.4 %
Prediction: LOW RISK - looks genuine
Advice: Looks safer, but still verify the company, role, stipend, and offer letter before sharing personal documents.
Danger signs: []
Good signs: ['unpaid', 'remote', 'internship', 'mentor', 'project', 'no fee']