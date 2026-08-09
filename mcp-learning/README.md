catatan ini juga di buat pakai ai agent

# MCP Product Server

## Ringkasan Project

File `server.py` menyiapkan server MCP bernama `Product Server` dengan data produk awal di memori:

- Laptop ASUS: 15
- Laptop Lenovo: 8
- Mouse Logitech: 25
- Keyboard Mechanical: 12

## Resource dan Tool MCP

`server.py` menyediakan:

- Resource `products://catalog`
  - Mengembalikan daftar produk dan stok dalam format string multi-baris.
- Tool `get_product_stock(product_name: str) -> str`
  - Mengembalikan stok untuk produk tertentu.
- Tool `search_product(keyword: str) -> str`
  - Mencari produk berdasarkan kata kunci nama.
- Tool `add_product(product_name: str, stock: int) -> str`
  - Menambahkan produk baru jika belum ada dan stok tidak negatif.

## Aktivitas yang sudah dilakukan

1. Menambahkan produk baru `Monitor LG` dengan stok 20 menggunakan tool MCP.
2. Mengecek stok `Monitor LG` dengan tool `get_product_stock` dan hasilnya adalah 20 unit.
3. Menguji penambahan produk `Mouse Logitech` dengan stok 50, tetapi tool menolak karena produk tersebut sudah ada.
4. Menguji penambahan produk `Flashdisk` dengan stok `-10`, tetapi tool menolak karena stok negatif tidak diizinkan.

## Catatan

- Semua perubahan yang dilakukan melalui tool MCP terjadi di state runtime server.
- `server.py` tidak diubah oleh operasi tool MCP selama sesi ini.
- Produk tambahan akan terlihat di `products://catalog` selama server MCP masih berjalan dengan state runtime yang sama.
