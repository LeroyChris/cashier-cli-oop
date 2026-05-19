# Cashier CLI OOP

A simple object-oriented restaurant cashier system implemented in Python.

## Overview

This project demonstrates a CLI-based point-of-sale (POS) application for a restaurant. It uses class inheritance to separate pricing components and tax calculation from transaction handling.

## Features

- Add menu items with unit price and quantity
- Automatically calculate subtotal, 10% VAT, and total amount
- Print a formatted payment receipt
- Accept payment input and display change or error messages

## Requirements

- Python 3.7 or later

## Usage

1. Open a terminal and change to the project root:

```bash
cd src
```

2. Run the application:

```bash
python main.py
```

3. Follow the prompts to enter customer details, add ordered items, and process payment.

## Project Structure

- `src/main.py` - Main command-line interface for the cashier system
- `src/module/KomponenHarga.py` - Base class for price components
- `src/module/PajakPPN.py` - VAT tax calculation component
- `src/module/TransaksiPOS.py` - Transaction logic and receipt generation

## Notes

- Values are displayed in Indonesian Rupiah (`Rp`) with thousands separators.
- Tax is fixed at 10% for this example implementation.
