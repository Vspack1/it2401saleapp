import math


from flask import render_template, request, redirect, flash, session
from flask_login import login_user, logout_user
from eapp import app, dao, login, utils


@app.route("/")
def index():
    products = dao.load_products(kw=request.args.get('kw'),
                                 cate_id=request.args.get('category_id'),
                                 page=int(request.args.get('page', 1)))
    page_size = app.config['PAGE_SIZE']
    return render_template('index.html', products=products, pages=math.ceil(dao.count_products()/page_size))


@app.route('/login')
def login_view():
    return render_template('login.html')

@app.route('/login', methods=['post'])
def login_process():
    username = request.form.get('username')
    password = request.form.get('password')
    u = dao.authenticate(username=username, password=password)
    if u:
        login_user(user=u)
    else:
        flash('Thong tin dang nhap khong hop le! Vui long kiem tra lai!', 'danger')
        return redirect('/login')

    next = request.args.get('next')
    if next:
        return redirect(next)

    return redirect('/admin')

@app.route('/register')
def register_view():
    return render_template('register.html')

@app.route('/register', methods=['post'])
def register_process():
    password = request.form.get('password')
    confirm = request.form.get('confirm')
    username = request.form.get('username')
    print(password, confirm)

    if not password or not confirm or password != confirm:
        flash('Mật khẩu KHÔNG khớp!', 'danger')
    elif dao.check_existing_username(username=username):
        flash(f'{username} da ton tai!', 'danger')
    else:
        data = request.form.copy()
        del data['confirm']
        avatar = request.files.get('avatar')

        try:
            dao.add_user(**data, avatar=avatar)
        except Exception as ex:
            flash(f'Dang ky that bai, do: f{str(ex)}')
        else:
            return redirect('/login')

    return redirect('/register')

@app.route('/cart')
def cart():
    return render_template('cart.html')

@app.route('/api/carts', methods=['post'])
def add_to_cart():
    cart = session.get('cart')
    if not cart:
        cart = {}

    id = str(request.json.get('id'))
    if id in cart:
        cart[id]["quantity"] += 1
    else:
        cart[id] = {
            "id": 1,
            "name": request.json.get('name'),
            "price": request.json.get('price'),
            "quantity": 1
        }

    session['cart'] = cart

    '''
    "1": {
        "id": 1,
        "name": "abc",
        "price": 123,
        "quantity": 2 
    },
    "2": {
        "id": 1,
        "name": "abc",
        "price": 123,
        "quantity": 1 
    }
    '''
    print(cart)

    return utils.count_cart(cart)

@app.route('/logout')
def logout_view():
    logout_user()
    return redirect('/login')

@app.context_processor
def common_responses():
    categories = dao.load_categories()

    return {
        'categories': categories
    }

@login.user_loader
def load_user(user_id):
    return dao.get_user_by_id(user_id)


if __name__ == '__main__':
    with app.app_context():
        from eapp import admin
        app.run(debug=True)