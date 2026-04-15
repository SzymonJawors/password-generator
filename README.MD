#  Secure Password Generator with Entropy Analysis

A Python utility that generates cryptographically secure passwords and calculates their strength using Shannon's entropy.

##  Features (EN)
* **Secure Randomness**: Uses the `secrets` module for high-quality randomness.
* **Entropy Calculation**: Measures password strength in bits.
* **Safety**: Includes error handling for user inputs.
* **Customizable**: Supports letters, digits, and special characters.

##  How it works
The script calculates entropy using the formula:
E = L * log2(R)
(L = Length, R = Pool Size)

---

# 🇵🇱 Generator Bezpiecznych Haseł z Analizą Entropii

Narzędzie w Pythonie do generowania bezpiecznych haseł i obliczania ich siły przy użyciu teorii entropii Shannona.

##  Funkcje (PL)
* **Bezpieczna losowość**: Wykorzystuje moduł `secrets` (bezpieczeństwo kryptograficzne).
* **Obliczanie entropii**: Mierzy siłę hasła w bitach.
* **Odporność**: Posiada obsługę błędów wprowadzanych danych.
* **Konfigurowalność**: Obsługuje litery, cyfry i znaki specjalne.

##  Installation / Instalacja
1. git clone https://github.com/SzymonJawors/password-generator.git
2. python generator.py