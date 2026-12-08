def sum_even(numbers: list) -> int:
    Sum = 0
    for number in numbers:
        if number % 2 == 0:
            Sum += number
    return Sum

    # TODO (Commit 2): Implement this function
    pass


class BankAccount:
    """A simple bank account class."""

    def __init__(self, owner: str, balance: float = 0.0):
        """Initialize a new bank account with the given owner and initial balance."""
        self._owner = owner
        self._balance = balance
    
        # TODO (Commit 3): Store owner and initial balance
        pass

    def deposit(self, amount: float) -> bool:
        """Add amount to balance if amount > 0 and return True; otherwise return False."""
        if amount > 0:
            self._balance += amount
            return True
        return False

        # TODO (Commit 3): Implement deposit
        pass

    def withdraw(self, amount: float) -> bool:
        """Subtract amount from balance if 0 < amount <= balance and return True; otherwise return False."""
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        return False
        # TODO (Commit 3): Implement withdraw
        pass

    def get_balance(self) -> float:
        """Return the current balance."""
        return self._balance
        # TODO (Commit 3): Return balance
        pass
