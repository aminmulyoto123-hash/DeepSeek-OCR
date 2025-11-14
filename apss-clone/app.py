from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from models import db, Product, Customer, Transaction, TransactionItem
from datetime import datetime, timedelta
from sqlalchemy import func
import random
import string

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///apss.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here'

CORS(app)
db.init_app(app)

def generate_code(prefix, length=8):
    """Generate random code for transactions"""
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))
    return f"{prefix}{random_str}"

# Initialize database
with app.app_context():
    db.create_all()
    
    # Add sample data if database is empty
    if Product.query.count() == 0:
        sample_products = [
            Product(name='Laptop ASUS', code='PROD001', category='Electronics', price=8500000, stock=10, description='Laptop ASUS ROG'),
            Product(name='Mouse Logitech', code='PROD002', category='Electronics', price=250000, stock=50, description='Mouse Gaming Logitech'),
            Product(name='Keyboard Mechanical', code='PROD003', category='Electronics', price=750000, stock=30, description='Keyboard Mechanical RGB'),
            Product(name='Monitor LG 24"', code='PROD004', category='Electronics', price=2500000, stock=15, description='Monitor LG 24 inch Full HD'),
            Product(name='Headset Gaming', code='PROD005', category='Electronics', price=450000, stock=25, description='Headset Gaming RGB'),
        ]
        db.session.bulk_save_objects(sample_products)
        
        sample_customers = [
            Customer(name='John Doe', email='john@example.com', phone='081234567890', address='Jakarta'),
            Customer(name='Jane Smith', email='jane@example.com', phone='081234567891', address='Bandung'),
            Customer(name='Bob Wilson', email='bob@example.com', phone='081234567892', address='Surabaya'),
        ]
        db.session.bulk_save_objects(sample_customers)
        db.session.commit()

# Routes - Pages
@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/products')
def products_page():
    return render_template('products.html')

@app.route('/pos')
def pos_page():
    return render_template('pos.html')

@app.route('/transactions')
def transactions_page():
    return render_template('transactions.html')

@app.route('/customers')
def customers_page():
    return render_template('customers.html')

# API Routes - Products
@app.route('/api/products', methods=['GET'])
def get_products():
    products = Product.query.all()
    return jsonify([p.to_dict() for p in products])

@app.route('/api/products/<int:id>', methods=['GET'])
def get_product(id):
    product = Product.query.get_or_404(id)
    return jsonify(product.to_dict())

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.json
    product = Product(
        name=data['name'],
        code=data['code'],
        category=data.get('category', ''),
        price=float(data['price']),
        stock=int(data.get('stock', 0)),
        description=data.get('description', '')
    )
    db.session.add(product)
    db.session.commit()
    return jsonify(product.to_dict()), 201

@app.route('/api/products/<int:id>', methods=['PUT'])
def update_product(id):
    product = Product.query.get_or_404(id)
    data = request.json
    
    product.name = data.get('name', product.name)
    product.code = data.get('code', product.code)
    product.category = data.get('category', product.category)
    product.price = float(data.get('price', product.price))
    product.stock = int(data.get('stock', product.stock))
    product.description = data.get('description', product.description)
    product.updated_at = datetime.utcnow()
    
    db.session.commit()
    return jsonify(product.to_dict())

@app.route('/api/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({'message': 'Product deleted successfully'})

# API Routes - Customers
@app.route('/api/customers', methods=['GET'])
def get_customers():
    customers = Customer.query.all()
    return jsonify([c.to_dict() for c in customers])

@app.route('/api/customers/<int:id>', methods=['GET'])
def get_customer(id):
    customer = Customer.query.get_or_404(id)
    return jsonify(customer.to_dict())

@app.route('/api/customers', methods=['POST'])
def create_customer():
    data = request.json
    customer = Customer(
        name=data['name'],
        email=data.get('email', ''),
        phone=data.get('phone', ''),
        address=data.get('address', '')
    )
    db.session.add(customer)
    db.session.commit()
    return jsonify(customer.to_dict()), 201

@app.route('/api/customers/<int:id>', methods=['PUT'])
def update_customer(id):
    customer = Customer.query.get_or_404(id)
    data = request.json
    
    customer.name = data.get('name', customer.name)
    customer.email = data.get('email', customer.email)
    customer.phone = data.get('phone', customer.phone)
    customer.address = data.get('address', customer.address)
    
    db.session.commit()
    return jsonify(customer.to_dict())

@app.route('/api/customers/<int:id>', methods=['DELETE'])
def delete_customer(id):
    customer = Customer.query.get_or_404(id)
    db.session.delete(customer)
    db.session.commit()
    return jsonify({'message': 'Customer deleted successfully'})

# API Routes - Transactions
@app.route('/api/transactions', methods=['GET'])
def get_transactions():
    transactions = Transaction.query.order_by(Transaction.created_at.desc()).all()
    return jsonify([t.to_dict() for t in transactions])

@app.route('/api/transactions/<int:id>', methods=['GET'])
def get_transaction(id):
    transaction = Transaction.query.get_or_404(id)
    return jsonify(transaction.to_dict())

@app.route('/api/transactions', methods=['POST'])
def create_transaction():
    data = request.json
    
    # Create transaction
    transaction = Transaction(
        transaction_code=generate_code('TRX'),
        customer_id=data.get('customer_id'),
        total_amount=float(data['total_amount']),
        payment_method=data.get('payment_method', 'cash'),
        payment_amount=float(data.get('payment_amount', 0)),
        change_amount=float(data.get('change_amount', 0)),
        status='completed'
    )
    db.session.add(transaction)
    db.session.flush()
    
    # Add transaction items and update stock
    for item_data in data['items']:
        product = Product.query.get(item_data['product_id'])
        if product:
            # Update stock
            product.stock -= item_data['quantity']
            
            # Create transaction item
            item = TransactionItem(
                transaction_id=transaction.id,
                product_id=product.id,
                product_name=product.name,
                quantity=item_data['quantity'],
                price=item_data['price'],
                subtotal=item_data['subtotal']
            )
            db.session.add(item)
    
    db.session.commit()
    return jsonify(transaction.to_dict()), 201

# API Routes - Dashboard Statistics
@app.route('/api/dashboard/stats', methods=['GET'])
def get_dashboard_stats():
    today = datetime.utcnow().date()
    
    # Total sales today
    today_sales = db.session.query(func.sum(Transaction.total_amount)).filter(
        func.date(Transaction.created_at) == today
    ).scalar() or 0
    
    # Total transactions today
    today_transactions = Transaction.query.filter(
        func.date(Transaction.created_at) == today
    ).count()
    
    # Total products
    total_products = Product.query.count()
    
    # Low stock products (stock < 10)
    low_stock = Product.query.filter(Product.stock < 10).count()
    
    # Recent transactions
    recent_transactions = Transaction.query.order_by(
        Transaction.created_at.desc()
    ).limit(5).all()
    
    # Sales by day (last 7 days)
    sales_by_day = []
    for i in range(6, -1, -1):
        date = today - timedelta(days=i)
        daily_sales = db.session.query(func.sum(Transaction.total_amount)).filter(
            func.date(Transaction.created_at) == date
        ).scalar() or 0
        sales_by_day.append({
            'date': date.isoformat(),
            'sales': float(daily_sales)
        })
    
    # Top selling products
    top_products = db.session.query(
        Product.name,
        func.sum(TransactionItem.quantity).label('total_sold')
    ).join(TransactionItem).group_by(Product.id).order_by(
        func.sum(TransactionItem.quantity).desc()
    ).limit(5).all()
    
    return jsonify({
        'today_sales': float(today_sales),
        'today_transactions': today_transactions,
        'total_products': total_products,
        'low_stock': low_stock,
        'recent_transactions': [t.to_dict() for t in recent_transactions],
        'sales_by_day': sales_by_day,
        'top_products': [{'name': p[0], 'total_sold': p[1]} for p in top_products]
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
