# CS 216 – Bitcoin Transaction & UTXO Simulator

## Team Name
**Strangerbitz**

## Team Members
1. Menni Hima Harika  – 240001046  
2. Gujjula Siri Sahasra – 240001032  
3. Chandana Lakshmi Subhadra – 240041009 
4. Gopisetti Pradhyumna – 240041018

## Introduction
This project is a simplified simulation of Bitcoin’s transaction system based on the
UTXO (Unspent Transaction Output) model. The goal of this project is to understand how Bitcoin handles transactions,
prevents double-spending, and confirms transactions through mining.

This simulator is **local and single-node**.  
It focuses only on transaction logic and UTXO management, without implementing
networking, cryptography, or consensus algorithms.

## What This Simulator Demonstrates
- How Bitcoin represents money using UTXOs instead of account balances
- How transactions consume old UTXOs and create new ones
- How transaction validity is checked
- How double-spending is prevented
- How a mempool stores unconfirmed transactions
- How mining confirms transactions and rewards miners with fees

## Project Structure
src/
-->main.py - program entry point
-->utxo_manager.py - UTXO storage and balance calculation
-->transaction.py - Transaction structure and ID generation
-->mempool.py - Mempool management and conflict detection
-->validator.py - Transaction validation rules
-->mining.py - Mining simulation and miner rewards

tests/
-->test_scenarios.py - Mandatory test cases

README.md - Project documentation
sample_output.txt - Sample run output

### How to Run the Program
## Requirements
- Python 3.8 or higher
- No external libraries required

### Run the Simulator
```bash
python src/main.py
```
Run Test Scenarios
 ```bash
 python tests/test_scenarios.py
```
 
### Transaction and Fee Model
Each transaction follows the Bitcoin rule:
--> sum(inputs) ≥ sum(outputs)
The transaction fee is calculated as:
--> fee = sum(inputs) − sum(outputs)
Zero-fee transactions are allowed when inputs  are equal  to outputs
Fees are not fixed, they depend on how outputs are constructed
Multi-input transactions are supported

### Double-Spending Prevention
Double-spending is prevented using two mechanisms:

1. UTXO Manager
-->Tracks confirmed and spendable outputs
-->A UTXO can be spent only once

2. Mempool
-->Tracks unconfirmed transactions
-->Maintains a set of UTXOs already spent by pending transactions
-->Rejects any transaction that attempts to reuse a spent UTXO

### Race Attack Simulation (Test Case 8)
The simulator demonstrates a race attack scenario where two conflicting transactions
attempt to spend the same UTXO.
-->The first transaction entering the mempool is accepted
-->Any later conflicting transaction is rejected
-->This follows Bitcoin’s first-seen rule
-->Fee size does not override transaction arrival order

### Mining Simulation
-->Mining is simulated as a local confirmation step:
-->Transactions are selected from the mempool
-->Input UTXOs are removed
-->Output UTXOs are added
-->Fees from all transactions are accumulated
-->The miner receives a unique coinbase UTXO as reward
-->Miner rewards accumulate correctly across multiple blocks.

### Design Decisions
-->Zero-fee transactions are supported
-->Multi-input transactions are supported
-->Unconfirmed UTXOs are not allowed to be spent (simplified design)
-->Mining is simulated without forks or networking
-->Focus is kept on correctness and clarity rather than optimization

### Conclusion
This project demonstrates the core logic behind Bitcoin’s UTXO-based transaction system, including transaction validation, mempool behavior, mining, and
double-spending prevention.
