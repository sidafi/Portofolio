def reverse_text(text):
    """
    Membalikkan urutan karakter dalam teks.

    Args:
        text (str): Teks yang akan dibalik

    Returns:
        str: Teks yang sudah dibalik
    """
    return text[::-1]


# Contoh penggunaan
if __name__ == "__main__":
    # Test dengan beberapa contoh
    contoh1 = "Hello World"
    print(f"Original: {contoh1}")
    print(f"Reversed: {reverse_text(contoh1)}")

    contoh2 = "Python"
    print(f"\nOriginal: {contoh2}")
    print(f"Reversed: {reverse_text(contoh2)}")

    contoh3 = "Halo, apa kabar?"
    print(f"\nOriginal: {contoh3}")
    print(f"Reversed: {reverse_text(contoh3)}")
