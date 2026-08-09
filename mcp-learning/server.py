from mcp.server import MCPServer

mcp = MCPServer("Product Server")

products = {
    "Laptop ASUS": 15,
    "Laptop Lenovo": 8,
    "Mouse Logitech": 25,
    "Keyboard Mechanical": 12
}


@mcp.resource("products://catalog")
def get_product_catalog() -> str:
    """Menyediakan katalog produk."""
    return "\n".join(
        f"{name} - Stok: {stock} unit"
        for name, stock in products.items()
    )


@mcp.tool()
def get_product_stock(product_name: str) -> str:
    """Mengambil jumlah stok berdasarkan nama produk."""

    if product_name not in products:
        return f"Produk '{product_name}' tidak ditemukan."

    return f"Stok {product_name} adalah {products[product_name]} unit."


@mcp.tool()
def search_product(keyword: str) -> str:
    """Mencari produk berdasarkan kata kunci."""

    results = [
        product_name
        for product_name in products
        if keyword.lower() in product_name.lower()
    ]

    if not results:
        return f"Tidak ditemukan produk dengan kata kunci '{keyword}'."

    return "Produk ditemukan:\n" + "\n".join(results)


@mcp.tool()
def add_product(product_name: str, stock: int) -> str:
    """Menambahkan produk baru ke katalog."""

    if product_name in products:
        return f"Produk '{product_name}' sudah ada."

    if stock < 0:
        return "Stok tidak boleh negatif."

    products[product_name] = stock

    return f"Produk '{product_name}' berhasil ditambahkan dengan stok {stock} unit."


if __name__ == "__main__":
    mcp.run()