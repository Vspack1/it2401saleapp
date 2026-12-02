function updateCartUI(data) {
    let elements = document.getElementsByClassName('cart-counter');
        for (let e of elements)
            e.innerText = data.total_quantity;

        elements = document.getElementsByClassName('cart-amount');
        for (let e of elements)
            e.innerText = data.total_amount.toLocaleString('en');
}

function addToCart(id, name, price) {
    fetch('/api/carts', {
        method: 'post',
        body: JSON.stringify({
            'id': id,
            'name': name,
            'price': price
        }),
        headers: {
            'Content-Type': 'application/json'
        }
    }).then(res => res.json()).then(data => {
        updateCartUI(data);
    });
}

function updateCart(id, obj) {
    fetch(`/api/carts/${id}`, {
        method: 'put',
        body: JSON.stringify({
            'quantity': obj.value
        }),
        headers: {
            'Content-Type': 'application/json'
        }
    }).then(res => res.json()).then(data => {
        updateCartUI(data);
    })
}

function deleteCart(id) {
    if (confirm("Bạn chắc chắn xóa không?") === true) {
        fetch(`/api/carts/${id}`, {
            method: 'delete'
        }).then(res => res.json()).then(data => {
            updateCartUI(data);

            let e = document.getElementById(`cart${id}`);
            e.style.display = 'none';
        })
    }


}