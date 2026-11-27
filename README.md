
# Restaurant Billing System

A console billing program written in Python 3. The cashier enters the items and quantities, and the program prints a bill with **subtotal, discount, GST and grand total**.

**PS No.:** 44
**Course:** Programming Fundamentals and Logic Building Using Python
**Student:** SAHIL KUMAR (RU-26-02151)
**Guide:** ARJIT SIR
**University:** Rungta International Skills University, Bhilai

---

## Features

- Shows the menu
- Takes many items in a loop (item name and quantity)
- Checks the item name and the quantity
- Calculates subtotal, discount, GST and grand total
- Prints a neat bill and clears the order for the next customer

## Menu

| Item  | Price (Rs.) |
|-------|-------------|
| Dosa  | 80          |
| Idli  | 40          |
| Thali | 150         |
| Tea   | 20          |

## Billing Rules

- **Discount:** 10% if the subtotal is **more than** Rs. 500 (no discount at exactly 500)
- **GST:** 5% of the amount **after** discount
- **Grand Total:** amount after discount + GST

## Concepts Used

Dictionary (menu), list (ordered items), functions, loops, conditions, input validation (`try/except`)

## How to Run

1. Install Python 3.8 or higher.
2. Download `restaurant_billing.py`.
3. Open a terminal in the same folder and run:

```
python restaurant_billing.py
```

## Program Menu

```
1. Show Menu
2. Order Item
3. Generate Bill
4. Exit
```

## Sample Output

**Order: Thali x4, Dosa x2, Tea x2**

```
------ Restaurant Bill ------
Thali x4 = 600 | Dosa x2 = 160 | Tea x2 = 40
Subtotal: 800 | Discount (10%): 80.00
GST (5%): 36.00
Grand Total: 756.00
```

**Order: Tea x1 (no discount)**

```
------ Restaurant Bill ------
Subtotal: 20 | Discount: 0.00
GST (5%): 1.00 | Grand Total: 21.00
```

## Test Cases

| No.  | Input                      | Output                                          | Result |
|------|----------------------------|-------------------------------------------------|--------|
| TC1  | Dosa, quantity 2           | `Dosa x2 added \| Amount: 160`                  | Pass   |
| TC2  | Tea x1, generate bill      | Grand Total: 21.00                              | Pass   |
| TC3a | Item: Pizza                | `Item not on the menu. Available: Dosa, Idli, Thali, Tea` | Pass |
| TC3b | Quantity: 0                | `Quantity must be at least 1.`                  | Pass   |
| TC3c | Quantity: abc              | `Invalid quantity. Enter a whole number.`       | Pass   |
| TC4  | Thali x4, Dosa x2, Tea x2  | Grand Total: 756.00                             | Pass   |

## Functions

| Function               | Work                                              |
|------------------------|---------------------------------------------------|
| `add_item()`           | Checks item and quantity, adds to the order list  |
| `calculate_subtotal()` | Adds price x quantity of all items                |
| `calculate_discount()` | 10% if subtotal is more than 500, else 0          |
| `calculate_gst()`      | 5% of the amount after discount                   |
| `calculate_total()`    | Amount + GST                                      |
| `generate_bill()`      | Calculates and prints the bill, clears the order  |

## Files

- `restaurant_billing.py` : the program (one file)
- `README.md` : this file
- Project report (Word) and presentation (PowerPoint)

## Future Work

- Payment options
- Graphical screen (GUI)
- Saving bills in a file or database
