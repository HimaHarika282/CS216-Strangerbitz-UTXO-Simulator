import time
import random

def mine_block(miner, mempool, utxo_manager, num_txs=5):
    if not mempool.transactions:
        print("Nothing to mine")
        return

    selected = mempool.transactions[:num_txs]
    total_fee = 0.0

    for tx in selected:
        input_sum = 0.0
        for inp in tx["inputs"]:
            utxo = utxo_manager.utxo_set[(inp["prev_tx"], inp["index"])]
            input_sum += utxo["amount"]
            utxo_manager.remove_utxo(inp["prev_tx"], inp["index"])

        output_sum = 0.0

        for idx, out in enumerate(tx["outputs"]):
            utxo_manager.add_utxo(
                tx["tx_id"],
                idx,
                out["amount"],
                out["address"]
            )
            output_sum += out["amount"]

        total_fee += (input_sum - output_sum)

    coinbase_tx_id = f"coinbase_{int(time.time())}_{random.randint(1000,9999)}"
    utxo_manager.add_utxo(coinbase_tx_id, 0, round(total_fee, 8), miner)

    for tx in selected:
        mempool.remove_transaction(tx["tx_id"])

    print("Block mined successfully!")
    print(f"Miner {miner} receives {round(total_fee, 8)} BTC")
