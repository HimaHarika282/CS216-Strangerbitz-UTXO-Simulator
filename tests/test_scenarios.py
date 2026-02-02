import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from utxo_manager import UTXOManager
from mempool import Mempool
from transaction import create_transaction
from validator import validate_transaction
from mining import mine_block

def setup():
    utxo = UTXOManager()
    mempool = Mempool()

    genesis = [
        ("Alice", 50), ("Bob", 30),
        ("Charlie", 20), ("David", 10), ("Eve", 5)
    ]
    for i, (name, amt) in enumerate(genesis):
        utxo.add_utxo("genesis", i, amt, name)

    return utxo, mempool

def test1_basic_transaction():
    print("\nTest 1: Basic Valid Transaction")
    utxo, mempool = setup()

    tx = create_transaction(
        inputs=[{"prev_tx": "genesis", "index": 0, "owner": "Alice"}],
        outputs=[
            {"amount": 10, "address": "Bob"},
            {"amount": 39.999, "address": "Alice"}
        ]
    )

    ok, msg = mempool.add_transaction(tx, utxo, validate_transaction)
    print("PASS" if ok else "FAIL", "-", msg)

def test2_double_spend_same_tx():
    print("\nTest 3: Double Spend in Same Transaction")
    utxo, mempool = setup()

    tx = create_transaction(
        inputs=[
            {"prev_tx": "genesis", "index": 0, "owner": "Alice"},
            {"prev_tx": "genesis", "index": 0, "owner": "Alice"}
        ],
        outputs=[{"amount": 20, "address": "Bob"}]
    )

    ok, msg = mempool.add_transaction(tx, utxo, validate_transaction)
    print("PASS" if not ok else "FAIL", "-", msg)

def test3_mempool_double_spend():
    print("\nTest 4: Mempool Double Spend")
    utxo, mempool = setup()

    tx1 = create_transaction(
        inputs=[{"prev_tx": "genesis", "index": 0, "owner": "Alice"}],
        outputs=[{"amount": 10, "address": "Bob"}]
    )

    tx2 = create_transaction(
        inputs=[{"prev_tx": "genesis", "index": 0, "owner": "Alice"}],
        outputs=[{"amount": 10, "address": "Charlie"}]
    )

    print(mempool.add_transaction(tx1, utxo, validate_transaction))
    print(mempool.add_transaction(tx2, utxo, validate_transaction))

def test4_insufficient_funds():
    print("\nTest 5: Insufficient Funds")
    utxo, mempool = setup()

    tx = create_transaction(
        inputs=[{"prev_tx": "genesis", "index": 1, "owner": "Bob"}],
        outputs=[{"amount": 35, "address": "Alice"}]
    )

    ok, msg = mempool.add_transaction(tx, utxo, validate_transaction)
    print("PASS" if not ok else "FAIL", "-", msg)

def test5_negative_amount():
    print("\nTest 6: Negative Amount")
    utxo, mempool = setup()

    tx = create_transaction(
        inputs=[{"prev_tx": "genesis", "index": 2, "owner": "Charlie"}],
        outputs=[{"amount": -5, "address": "Bob"}]
    )

    ok, msg = mempool.add_transaction(tx, utxo, validate_transaction)
    print("PASS" if not ok else "FAIL", "-", msg)

def test6_zero_fee():
    print("\nTest 7: Zero Fee Transaction")
    utxo, mempool = setup()

    tx = create_transaction(
        inputs=[{"prev_tx": "genesis", "index": 3, "owner": "David"}],
        outputs=[{"amount": 10, "address": "Bob"}]
    )

    ok, msg = mempool.add_transaction(tx, utxo, validate_transaction)
    print("PASS" if ok else "FAIL", "-", msg)

def test7_race_attack():
    print("\nTest 8: Race Attack (First Seen Rule)")
    utxo, mempool = setup()

    low_fee_tx = create_transaction(
        inputs=[{"prev_tx": "genesis", "index": 0, "owner": "Alice"}],
        outputs=[{"amount": 49.999, "address": "Bob"}]
    )

    high_fee_tx = create_transaction(
        inputs=[{"prev_tx": "genesis", "index": 0, "owner": "Alice"}],
        outputs=[{"amount": 40, "address": "Charlie"}]
    )

    print("Low fee:", mempool.add_transaction(low_fee_tx, utxo, validate_transaction))
    print("High fee:", mempool.add_transaction(high_fee_tx, utxo, validate_transaction))

def test8_mining_flow():
    print("\nTest 9: Complete Mining Flow")
    utxo, mempool = setup()

    tx = create_transaction(
        inputs=[{"prev_tx": "genesis", "index": 4, "owner": "Eve"}],
        outputs=[{"amount": 4.999, "address": "Bob"}]
    )

    mempool.add_transaction(tx, utxo, validate_transaction)
    mine_block("Miner1", mempool, utxo)

    print("Miner balance:", utxo.get_balance("Miner1"))

def run_all_tests():
    test1_basic_transaction()
    test2_double_spend_same_tx()
    test3_mempool_double_spend()
    test4_insufficient_funds()
    test5_negative_amount()
    test6_zero_fee()
    test7_race_attack()
    test8_mining_flow()

if __name__ == "__main__":
    run_all_tests()
