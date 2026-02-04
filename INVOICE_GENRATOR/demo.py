from tkinter import *
from fpdf import FPDF

window = Tk()
window.title("Invoice Generator")

medicines = {
    "Medicine A": 10,
    "Medicine B": 20,
    "Medicine C": 30,
    "Medicine D": 40,
}

cart = []

def calculate_total():
    return sum(item[2] for item in cart)

def update_invoice_text():
    invoice_text.delete(1.0, END)
    for item in cart:
        invoice_text.insert(END, f'\nMedicine: {item[0]}\nQuantity: {item[1]}\nTotal: {item[2]}\n') 

def add_medicine():
    selected_medicine = medicine_listbox.get(ANCHOR)
    try:
        quantity = int(quantity_entry.get())
        if quantity <= 0:
            raise ValueError
    except ValueError:
        invoice_text.insert(END, "\nInvalid quantity. Please enter a positive integer.\n")
        return

    price = medicines[selected_medicine]
    item_total = price * quantity
    cart.append((selected_medicine, quantity, item_total))

    total_amount_entry.delete(0, END)
    total_amount_entry.insert(END, str(calculate_total()))
    quantity_entry.delete(0, END)
    update_invoice_text()

def generate_invoice():
    customer_name = customer_entry.get()
    if not customer_name:
        invoice_text.insert(END, "\nPlease enter a customer name before generating the invoice.\n")
        return

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.cell(0, 10, "Invoice", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.cell(0, 10, f'Customer: {customer_name}', new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 10, "", new_x="LMARGIN", new_y="NEXT")

    for item in cart:
        medicine_name, quantity, item_total = item
        pdf.multi_cell(0, 10, f"Medicine: {medicine_name}\nQuantity: {quantity}\nTotal: {item_total}")
        pdf.cell(0, 5, "", new_x="LMARGIN", new_y="NEXT")

    pdf.cell(0, 10, "Total Amount: " + str(calculate_total()), new_x="LMARGIN", new_y="NEXT", align="L")
    pdf.output("invoice.pdf")
    invoice_text.insert(END, "\nInvoice generated as 'invoice.pdf'\n")


# UI Elements
medicine_label = Label(window, text="Medicine:")
medicine_label.pack()

medicine_listbox = Listbox(window, selectmode=SINGLE)
for medicine in medicines:
    medicine_listbox.insert(END, medicine)
medicine_listbox.pack()

quantity_label = Label(window, text='Quantity:')
quantity_label.pack()
quantity_entry = Entry(window)
quantity_entry.pack()

add_button = Button(window, text="Add Medicine", command=add_medicine)
add_button.pack()

total_amount_label = Label(window, text="Total Amount:")
total_amount_label.pack()
total_amount_entry = Entry(window)
total_amount_entry.pack()

customer_label = Label(window, text="Customer Name:")
customer_label.pack()
customer_entry = Entry(window)
customer_entry.pack()

generate_button = Button(window, text="Generate Invoice", command=generate_invoice)
generate_button.pack()

invoice_text = Text(window, height=12, width=50)
invoice_text.pack()

window.mainloop()
