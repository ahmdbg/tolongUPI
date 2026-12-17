from datetime import datetime


def format_rupiah(amount):
    return f"Rp {int(amount):,}".replace(",", ".")


def display_invoice(request):
    invoice_date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    print("\n" + "=" * 45)
    print("              TOLONG UPI")
    print("                 INVOICE")
    print("=" * 45)

    print(f"Invoice Number : INV-{request['id']:04d}")
    print(f"Invoice Date   : {invoice_date}")

    print("-" * 45)
    print(f"Request ID     : {request['id']}")
    print(f"Category       : {request['jenis']}")
    print(f"Description    : {request['deskripsi']}")
    print(f"Requester      : {request['pemberi']}")
    print(f"Service Provider: {request['penerima']}")

    print("-" * 45)
    print(f"Reward         : {format_rupiah(request['imbalan'])}")

    print("-" * 45)
    print("Payment Status : COMPLETED")
    print("Work Status    : COMPLETED")
    print("=" * 45)
    print("       Thank you for using TOLONG UPI!")
    print("=" * 45 + "\n")
