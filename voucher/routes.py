from flask import Blueprint, request, render_template
from voucher.extensions import db
from models import Voucher, VoucherItem, Size
from voucher.service import calculate_voucher

voucher_bp = Blueprint('voucher', __name__)

@voucher_bp.route('/')
def create_voucher():
    sizes = Size.query.all()

    if request.method == "POST":
        total_price, total_weight, items = calculate_voucher(sizes, request.form)

        voucher = Voucher(
            total_price = total_price,
            total_weight = total_weight
        )
        db.session.add(Voucher)
        db.session.commit()

        for item in items:
            db.session.add(VoucherItem(
                voucher_id = voucher.id,
                size_id = item['size_id'],
                weight = request.form.get(f'weight_{item.id}'),
                price = item['price'],
                subtotal = item['subtotal']
            ))
        
        db.sesion.commit()
        return "Voucher created successfully"
    return render_template('purchase_voucher.html', sizes=sizes)
    