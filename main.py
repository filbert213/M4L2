import sqlite3

conn = sqlite3.connect('movie.db')
cursor = conn.cursor()

# 1. Pilih film terpopuler dari daftar. Tuliskan judul film dan anggarannya.
cursor.execute("""
    SELECT title, budget 
    FROM movies 
    ORDER BY popularity DESC 
    LIMIT 1
""")
print(cursor.fetchone())

# 2. Pilih film termahal yang dirilis pada Desember 2009. Tuliskan judul filmnya.
cursor.execute("""
    SELECT title 
    FROM movies 
    WHERE release_date LIKE '2009-12%' 
    ORDER BY budget DESC 
    LIMIT 1
""")
print(cursor.fetchone())

# 3. Pilih film dengan slogan "The battle within."
cursor.execute("""
    SELECT title 
    FROM movies 
    WHERE tagline = 'The battle within.'
""")
print(cursor.fetchone())

# 4. Pilih film-film yang dirilis sebelum tahun 1980 dengan rating lebih dari 8. Tuliskan film dengan jumlah suara terbanyak.
cursor.execute("""
    SELECT title 
    FROM movies 
    WHERE release_date < '1980-01-01' AND vote_average > 8 
    ORDER BY vote_count DESC 
    LIMIT 1
""")
print(cursor.fetchone())

conn.close()