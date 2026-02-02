from utxo_manager import UTXOManager
from mempool import Mempool
from validator import validate_transaction
from transaction import create_transaction
from mining import mine_block

# Import tests
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "tests")))
import test_scenarios


def print_genesis():
    print("=== Bitcoin Transaction Simulator ===")
    print("Initial UTXOs ( Genesis Block ) :")
    print("- Alice : 50.0 BTC")
    print("- Bob : 30.0 BTC")
    print("- Charlie : 20.0 BTC")
    print("- David : 10.0 BTC")
    print("- Eve : 5.0 BTC\n")


def main():
    utxo_manager = UTXOManager()
    mempool = Mempool()

    genesis = [
        ("Alice", 50.0),
        ("Bob", 30.0),
        ("Charlie", 20.0),
        ("David", 10.0),
        ("Eve", 5.0)
    ]

    for i, (name, amt) in enumerate(genesis):
        utxo_manager.add_utxo("genesis", i, amt, name)

    print_genesis()

    while True:
        print("Main Menu :")
        print("1. Create new transaction")
        print("2. View UTXO set")
        print("3. View mempool")
        print("4. Mine block")
        print("5. Run test scenarios")
        print("6. Exit\n")

        choice = input("Enter choice : ").strip()

        if choice == "1":
            sender = input("Enter sender : ")
            balance = utxo_manager.get_balance(sender)
            print(f"Available balance : {balance} BTC")

            receiver = input("Enter recipient : ")
            amount = float(input("Enter amount : \n"))

            utxos = utxo_manager.get_utxos_for_owner(sender)
            if not utxos:
                print("Insufficient funds")
                continue

            DEFAULT_FEE = 0.001
            inputs = []
            total = 0.0

            for (ref, utxo) in utxos:
                inputs.append({
                    "prev_tx": ref[0],
                    "index": ref[1],
                    "owner": sender
                })
                total += utxo["amount"]
                if total >= amount:
                    break

            if total < amount:
                print("Insufficient funds")
                continue

            if total == amount:
                fee = 0.0
            else:
                fee = DEFAULT_FEE
                if total < amount + fee:
                    print("Insufficient funds for fee")
                    continue

            change = round(total - amount - fee, 8)

            outputs = [
                {"amount": amount, "address": receiver}
            ]

            if change > 0:
                outputs.append({"amount": change, "address": sender})

            tx = create_transaction(inputs=inputs, outputs=outputs)

            print("\nCreating transaction ...")
            ok, msg = mempool.add_transaction(tx, utxo_manager, validate_transaction)

            if ok:
                print(f"Transaction valid ! Fee : {fee} BTC")
                print(f"Transaction ID : {tx['tx_id']}")
                print("Transaction added to mempool .")
                print(f"Mempool now has {len(mempool.transactions)} transactions .")
            else:
                print("Transaction rejected :", msg)

        elif choice == "2":
            print("\nCurrent UTXO Set:")
            for k, v in utxo_manager.utxo_set.items():
                print(k, "->", v)

        elif choice == "3":
            print("\nMempool Transactions:")
            for tx in mempool.transactions:
                print(tx["tx_id"])

        elif choice == "4":
            miner = input("Enter miner name : ")
            print("Mining block ...")
            mine_block(miner, mempool, utxo_manager)

        elif choice == "5":
            print("\nSelect test scenario :")
            print("1. Run ALL mandatory tests")
            print("2. Double-spend test only\n")

            t = input("Enter choice : ").strip()
            print("Running test ...\n")

            if t == "1":
                test_scenarios.run_all_tests()
            elif t == "2":
                test_scenarios.test3_mempool_double_spend()
            else:
                print("Invalid test option")

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
