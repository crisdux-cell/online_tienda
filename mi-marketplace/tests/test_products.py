def test_create_product_without_token(client):
    # Intentamos crear un producto sin enviar cabecera de autorización
    response = client.post("/products/", json={
        "name": "Producto Prueba",
        "price": 10.0,
        "stock": 5
    })
    # Esperamos que la API nos rechace (401 Unauthorized)
    assert response.status_code == 401