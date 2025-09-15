import tkinter as tk
from tkinter import ttk
from datetime import datetime


class CafeReceiptApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cafe Receipt System")

        # Fixed size for screen 1 (payment screen)
        self.root.geometry("500x400")
        self.root.configure(bg="#2c3e50")

        # Default customer/order info
        self.customer = "MAX"
        self.address = "JANIUAY"
        self.contact = "09876"
        self.orders = [
            {"name": "Mineral Water", "quantity": 1, "price": 20.00},
            {"name": "Soda", "quantity": 1, "price": 30.00},
            {"name": "Coffee", "quantity": 2, "price": 50.00},
            {"name": "Burger", "quantity": 1, "price": 120.00}
        ]

        # Main frames
        self.payment_frame = tk.Frame(root, bg="#F8EEDF", padx=30, pady=30)
        self.receipt_frame = tk.Frame(root, bg="#F8EEDF", padx=20, pady=20)

        self.create_payment_screen()
        self.payment_frame.pack(expand=True, fill="both")

    def create_payment_screen(self):
        tk.Label(self.payment_frame, text="Select Payment Method",
                 font=("Segoe UI", 18, "bold"), bg="#F8EEDF", fg="#2c3e50").pack(pady=20)

        cash_btn = tk.Button(self.payment_frame, text="💵 Cash Payment",
                             font=("Segoe UI", 16, "bold"), bg="#4CAF50", fg="white",
                             padx=10, pady=10, width=20,
                             command=lambda: self.show_receipt("Cash"))
        cash_btn.pack(pady=15)

        card_btn = tk.Button(self.payment_frame, text="💳 Card Payment",
                             font=("Segoe UI", 16, "bold"), bg="#2196F3", fg="white",
                             padx=10, pady=10, width=20,
                             command=lambda: self.show_receipt("Card"))
        card_btn.pack(pady=15)

    def show_receipt(self, method):
        self.payment_frame.pack_forget()
        self.root.geometry("")  # Auto resize

        for widget in self.receipt_frame.winfo_children():
            widget.destroy()

        # =================== RECEIPT PAPER FRAME ===================
        paper = tk.Frame(self.receipt_frame, bg="white", bd=2, relief="solid")
        paper.pack(padx=30, pady=30, fill="both")

        # Receipt header
        tk.Label(paper, text="CAFE RECEIPT",
                 font=("Courier New", 15, "bold"), bg="white", fg="black").pack(pady=10)
        tk.Label(paper, text="123 ILOILO, CITY\nTel: 123-456-7890",
                 font=("Courier New", 10), bg="white").pack(pady=5)

        # Customer info
        info_text = (
            f"Date & Time: {datetime.now().strftime('%m/%d/%Y, %I:%M:%S %p')}\n"
            f"Name: {self.customer}\n"
            f"Address: {self.address}\n"
            f"Contact: {self.contact}\n"
            f"Payment: {method}"
        )
        tk.Label(paper, text=info_text,
                 font=("Courier New", 12), bg="white", anchor="w", justify="left").pack(fill="x", pady=5)

        # Orders
        tk.Label(paper, text="Orders:",
                 font=("Courier New", 12, "bold"), bg="white", anchor="w").pack(anchor="w", pady=5)

        total = 0
        for item in self.orders:
            row = tk.Frame(paper, bg="white")
            row.pack(fill="x", padx=5)

            # Item name + quantity (left)
            tk.Label(row, text=f"{item['name']} x{item['quantity']}",
                     font=("Courier New", 12), bg="white", anchor="w").pack(side="left")

            # Price (right with peso sign)
            price = item['price'] * item['quantity']
            tk.Label(row, text=f"₱{price:.2f}",
                     font=("Courier New", 12), bg="white", anchor="e").pack(side="right")

            total += price

        # Separator line
        tk.Label(paper, text="-" * 40,
                 font=("Courier New", 12), bg="white").pack(fill="x", pady=5)

        # Total (right aligned)
        total_row = tk.Frame(paper, bg="white")
        total_row.pack(fill="x", padx=5)
        tk.Label(total_row, text="Total:",
                 font=("Courier New", 14, "bold"), bg="white", anchor="w").pack(side="left")
        tk.Label(total_row, text=f"₱{total:.2f}",
                 font=("Courier New", 14, "bold"), bg="white", anchor="e").pack(side="right")

        # Footer
        tk.Label(paper, text="PLEASE VISIT US AGAIN\nTHANK YOU!",
                 font=("Courier New", 10, "italic"), bg="white").pack(pady=10)

        # ============================================================

        self.receipt_frame.pack(expand=True, fill="both")
        self.root.update_idletasks()
        self.root.geometry(f"{self.receipt_frame.winfo_reqwidth()}x{self.receipt_frame.winfo_reqheight() + 40}")


if __name__ == "__main__":
    root = tk.Tk()
    app = CafeReceiptApp(root)
    root.mainloop()
