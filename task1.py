import mmh3

class BloomFilter:
    """A simple implementation of a Bloom Filter data structure."""
    def __init__(self, size, num_hashes):
        self.size = size
        self.num_hashes = num_hashes
        # Simple bit array representation
        self.bit_array = [0] * size

    def add(self, item):
        """Add item to the Bloom filter by setting the corresponding bits to 1."""
        # Use mmh3 with different seeds (i) for multiple independent hash functions
        for i in range(self.num_hashes):
            index = mmh3.hash(item, i) % self.size
            self.bit_array[index] = 1

    def contains(self, item):
        """
        Check if item might be in the Bloom filter.
        Returns False if definitely not present, True if possibly present (with potential false positives).
        """
        for i in range(self.num_hashes):
            index = mmh3.hash(item, i) % self.size
            if self.bit_array[index] == 0:
                return False
        return True


def check_password_uniqueness(bloom: BloomFilter, new_passwords):
    """Checks a list of passwords against the Bloom Filter and updates the filter with unique ones."""
    results = {}

    for password in new_passwords:
        if bloom.contains(password):
            # Item is possibly already used (false positive possible)
            results[password] = "already used"
        else:
            # Item is definitely new, add it to the filter
            bloom.add(password)
            results[password] = "unique"

    return results


# Example Usage
if __name__ == "__main__":
    # Initialize the Bloom filter (size=1000, 3 hash functions)
    bloom = BloomFilter(size=1000, num_hashes=3)

    # Add existing passwords
    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)

    # Check new passwords
    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest"]
    results = check_password_uniqueness(bloom, new_passwords_to_check)

    # Display results
    print("--- Password Uniqueness Check Results ---")
    for password, status in results.items():
        print(f"Password '{password}' is {status}.")
