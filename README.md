
# vending-machine-oop

A small Python OOP project that simulates vending machine sales end-to-end (inventory, purchasing, and basic reporting).

## Goal
Build a clean, class-based system that models a vending machine realistically: items have stock, users insert money, purchases validate constraints, and the machine returns change while updating state safely.

## What it does
- Models products with price + inventory
- Handles purchases with validation (in-stock checks, sufficient balance, etc.)
- Updates machine state (inventory + balance) reliably per transaction
- Outputs a simple summary of sales / totals (depending on the run)

## Files
- `vending.py` — main implementation (classes + logic)

## How to run
```bash
python3 vending.py
```

## Skills demonstrated
Object-oriented design, clean state management, input validation, and readable modular code.
