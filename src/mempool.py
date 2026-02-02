class Mempool:
    def __init__(self, max_size=50):
        self.transactions = []
        self.spent_utxos = set()
        self.max_size = max_size

    def add_transaction(self, tx, utxo_manager, validator):
        valid, msg = validator(tx, utxo_manager, self)
        if not valid:
            return False, msg

        if len(self.transactions) >= self.max_size:
            return False, "Mempool full"

        self.transactions.append(tx)
        for inp in tx["inputs"]:
            self.spent_utxos.add((inp["prev_tx"], inp["index"]))

        return True, "Transaction added to mempool"

    def remove_transaction(self, tx_id):
        self.transactions = [tx for tx in self.transactions if tx["tx_id"] != tx_id]
        self.spent_utxos.clear()

    def get_top_transactions(self, n):
        def fee(tx):
            return sum(
                utxo_manager.utxo_set[(i["prev_tx"], i["index"])]["amount"]
                for i in tx["inputs"]
            ) - sum(o["amount"] for o in tx["outputs"])

        return sorted(self.transactions, key=fee, reverse=True)[:n]

    def clear(self):
        self.transactions.clear()
        self.spent_utxos.clear()
