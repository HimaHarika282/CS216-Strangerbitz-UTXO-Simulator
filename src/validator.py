def validate_transaction(tx, utxo_manager, mempool):
    seen_inputs = set()
    input_sum = 0
    output_sum = 0

    for inp in tx["inputs"]:
        key = (inp["prev_tx"], inp["index"])

        if key in seen_inputs:
            return False, "Double spend inside same transaction"

        seen_inputs.add(key)

        if not utxo_manager.exists(*key):
            return False, f"UTXO {key} does not exist"

        if key in mempool.spent_utxos:
            return False, f"UTXO {key} already spent in mempool"

        utxo = utxo_manager.utxo_set[key]
        if utxo["owner"] != inp["owner"]:
            return False, "Invalid owner"

        input_sum += utxo["amount"]

    for out in tx["outputs"]:
        if out["amount"] < 0:
            return False, "Negative output not allowed"
        output_sum += out["amount"]

    if input_sum < output_sum:
        return False, "Insufficient funds"

    return True, f"Valid transaction. Fee = {input_sum - output_sum}"
