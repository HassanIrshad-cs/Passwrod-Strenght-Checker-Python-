# Password Strength Checker

A Python program that checks whether a password is **Weak**, **Medium**, or **Strong** based on its length and character variety.

Project 1 of the DecodeLabs Cyber Security Industrial Training Kit.

## How it works

The program checks:
- Password length
- Presence of lowercase letters
- Presence of uppercase letters
- Presence of numbers
- Presence of symbols

Based on these, it classifies the password and gives suggestions to improve it if it's not already Strong.

## Strength rules

- **Weak**: less than 8 characters, or fails most checks
- **Medium**: at least 8 characters with at least 3 of the 4 character types
- **Strong**: at least 12 characters with all 4 character types

## Usage

```
python3 password_strength_checker.py
```

You'll be prompted to enter a password, and the program will display its strength along with suggestions for improvement.

## Example

```
=== Password Strength Checker ===
Enter a password to check: Abcdef1!

Password Strength: Medium
Suggestions to improve your password:
  - Use at least 12 characters for a Strong rating.
```
