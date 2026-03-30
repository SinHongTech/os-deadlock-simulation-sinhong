import threading
import time

class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.lock = threading.Lock()

def transfer(from_acc, to_acc, amount):
    """Simulate a transfer between two accounts (deadlock-prone)."""
    print(f"{threading.current_thread().name} trying to lock {from_acc.name}")
    with from_acc.lock:
        print(f"{threading.current_thread().name} locked {from_acc.name}")
        time.sleep(1)  # Simulate some processing
        print(f"{threading.current_thread().name} trying to lock {to_acc.name}")
        with to_acc.lock:
            print(f"{threading.current_thread().name} locked {to_acc.name}")
            if from_acc.balance >= amount:
                from_acc.balance -= amount
                to_acc.balance += amount
                print(f"{threading.current_thread().name} transferred {amount} from {from_acc.name} to {to_acc.name}")
            print(f"{threading.current_thread().name} released {to_acc.name}")
        print(f"{threading.current_thread().name} released {from_acc.name}")

def transfer_global_order(from_acc, to_acc, amount):
    """Transfer with global ordering to avoid deadlock."""
    # Lock accounts by sorted name (global ordering)
    first, second = sorted([from_acc, to_acc], key=lambda x: x.name)
    print(f"{threading.current_thread().name} trying to lock {first.name}")
    with first.lock:
        print(f"{threading.current_thread().name} locked {first.name}")
        time.sleep(1)
        print(f"{threading.current_thread().name} trying to lock {second.name}")
        with second.lock:
            print(f"{threading.current_thread().name} locked {second.name}")
            if from_acc.balance >= amount:
                from_acc.balance -= amount
                to_acc.balance += amount
                print(f"{threading.current_thread().name} transferred {amount} from {from_acc.name} to {to_acc.name}")
            print(f"{threading.current_thread().name} released {second.name}")
        print(f"{threading.current_thread().name} released {first.name}")

if __name__ == "__main__":
    # Create two accounts
    accountA = Account("A", 1000)
    accountB = Account("B", 1000)

    # print("=== Deadlock Example ===")
    # # Two threads trying to transfer money in opposite directions
    # t1 = threading.Thread(target=transfer, args=(accountA, accountB, 100), name="T1")
    # t2 = threading.Thread(target=transfer, args=(accountB, accountA, 200), name="T2")
    # t1.start()
    # t2.start()
    # t1.join()
    # t2.join()
    # print(f"Final balances: A={accountA.balance}, B={accountB.balance}\n")

    # Reset balances
    # accountA.balance = 1000
    # accountB.balance = 1000

    print("=== Global Ordering Solution ===")
    t3 = threading.Thread(target=transfer_global_order, args=(accountA, accountB, 100), name="T3")
    t4 = threading.Thread(target=transfer_global_order, args=(accountB, accountA, 200), name="T4")
    t3.start()
    t4.start()
    t3.join()
    t4.join()
    print(f"Final balances: A={accountA.balance}, B={accountB.balance}")