
#import sqlite3 as sq

#with sq.connect("baza.db") as con:
 #  cur = con.cursor()

    # Jadvallarni yaratish
 #  cur.execute("""CREATE TABLE IF NOT EXISTS users(
 #  id INTERGER PRIMARY KEY,
 #  first_name TEXT,
  # last_name,
   #age INTEGER                          
  # )""")
    
   #    cur.execute("""CREATE TABLE IF NOT EXISTS xaridlar(
   #id INTERGER PRIMARY KEY,
   #first_name TEXT,
   #ast_name,
   #age INTEGER
   #)""")
    # 1 - usul: INSERT OR IGNORE
   #cur.execute("""INSERT OR IGNORE users (id, first_name, last_name, age)
    #           VALUES (1, 'Olovuddin', 'OLIMOV', 18)""")
   #cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age )
    #           VALUES (2, 'Anvar', 'Davronov', 15)""")
   #cur.execute("""INSERT OR IGNORE xaridlar (id, user_id, product_name, prise)
    #           VALUES(1, 1, 'Olma' , 2500)""")
    #cur.execute("""INSERT OR IGNORE xaridlar (id, user_id, product_name, prise)
     #          VALUES(2, 2, 'Uzum' , 1500)""")

  # con.commit()


   #print(f"Users jadvali foydalanuvchilari: ")
   #cur.execute("SELECT * FROM users")
   #for row in cur.fetchall():
    #   print(row)

 #     print(f"Users jadvali foydalanuvchilari: ")
  # cur.execute("SELECT * FROM xaridlar")
   #for row in cur.fetchall():
    #   print(row) #





#import sqlite3 as sq
#with sq.connect("baza.db") as con:
# cur = con.cursor()

#     Jadvallarni yaratish
 #  cur.execute("""CREATE TABLE IF NOT EXISTS users(
  # id INTERGER PRIMARY KEY,
  # first_name TEXT,
  # last_name TEXT,
  # #age INTEGER                          
  # )""")
    
  #   cur.execute("""CREATE TABLE IF NOT EXISTS xaridlar(
 #  id INTERGER PRIMARY KEY,
 #  User_id INTEGER,
 #  product_name TEXT,
 #  price INTEGER
  # )""")

  # cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age )
   #           VALUES (1, 'Mulkamol', 'Baydjayov', 17)""")
  #  cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age )
   #           VALUES (2, 'Sarvar', 'Madiyorov', 17)""")
  #  cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age )
   #           VALUES (2, 'Suhrobbek', 'Madaminov', 17)""")
  #  cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age )
   #           VALUES (2, 'Navrozbek', 'Allamov', 17)""")
  #  cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age )
   #           VALUES (2, 'Saidjon', 'Xakimov', 17)""")
  #  cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age )
  #            VALUES (2, 'Sarvar', 'Salimov', 17)""")
   # cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age )
   #           VALUES (2, 'Talibjon', 'Janbayev', 17)""")
  #  cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age )
 #             VALUES (2, 'Shokirjon', 'Salayev', 17)""")






import sqlite3 as sq

with sq.connect("database.db") as con:
    cur = con.cursor()

    # Jadvalarni yaratish
    cur.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        first_name TEXT,
        last_name TEXT,
        age INTEGER
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS xaridlar (
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        product_name TEXT,
        price INTEGER
    )""")

    # MA'LUMOT QO‘SHISH (DUBLIKAT BO‘LMASIN)

    # 1-usul:  INSERT OR IGNORE in users
    cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age) 
                   VALUES (1, 'Xusniddin', 'Urinbayev', 18)""")
    
    cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age) 
                   VALUES (2, 'Anvar', 'Davronov', 15)""")
    cur.execute("""INSERT OR IGNORE INTO users (id, first_name, last_name, age) 
                   VALUES (3, 'Doston', 'Ibrohimov', 16)""")

    # 2-usul: INSERT OR IGNORE in xaridlar
    cur.execute("""INSERT OR IGNORE INTO xaridlar (id, user_id, product_name, price) 
                   VALUES (1, 1, 'Olma', 25000)""")
    cur.execute("""INSERT OR IGNORE INTO xaridlar (id, user_id, product_name, price)
                   VALUES (2, 2, 'Ananas', 35000)""")
    cur.execute("""INSERT OR IGNORE INTO xaridlar (id, user_id, product_name, price) 
                   VALUES (3, 3, 'Uzum', 15000)""")

    con.commit()

    # MA'LUMOTLARNI CHIQARISH

   # print("=== Foydalanuvchilar ===")
  #  cur.execute("SELECT * FROM users")
  #  for row in cur.fetchall():
   #    print(row)

 #   print("\n=== Xaridlar ===")
 #   cur.execute("SELECT * FROM xaridlar")
 #   for row in cur.fetchall():
  #      print(row)

 #   print("\n=== Foydalanuvchi va Xaridlari (JOIN) ===")
 #   cur.execute("""
  #      SELECT u.first_name, u.last_name, x.product_name, x.price
  #      FROM users u
   #     LEFT JOIN xaridlar x ON u.id = x.user_id
  #  """)
 #   for row in cur.fetchall():
  #      print(row)

    # DELETE - MA'LUMOTLARNI O'CHIRISH

    # 1) Bitta qatorni o'chirish (WHERE bilan)
    # id=2 bo'lgan foydalanuvchini o'chiramiz
 #   cur.execute("DELETE FROM users WHERE id = 2")
  #  con.commit()

  #  print("\n=== id=2 o'chirilgandan keyin users jadvali ===")
  #  cur.execute("SELECT * FROM users")
  #  for row in cur.fetchall():
  #      print(row)

    # 2) Shart bo'yicha o'chirish
    # Narxi 20000 dan past bo'lgan xaridlarni o'chiramiz
 #   cur.execute("DELETE FROM xaridlar WHERE price < 20000")
  #  con.commit()

   # print("\n=== Narxi 20000 dan past xaridlar o'chirildi ===")
   # cur.execute("SELECT * FROM xaridlar")
   # for row in cur.fetchall():
    #    print(row)

    # 3) Jadvaldagi BARCHA ma'lumotlarni o'chirish (jadval o'zi qoladi)
   # cur.execute("DELETE FROM xaridlar")
   # con.commit()

   # print("\n=== xaridlar jadvali tozalandi (jadval bor, lekin bo'sh) ===")
  #  cur.execute("SELECT * FROM xaridlar")
  #  print(cur.fetchall())  # [] - bo'sh ro'yxat


    # DROP TABLE - JADVALNI BUTUNLAY YO'Q QILISH

    # DROP TABLE jadvalni o'zi bilan birga barcha ma'lumotlarni yo'q qiladi
    # IF EXISTS - agar jadval mavjud bo'lmasa xatolik bermaydi
  #  cur.execute("DROP TABLE IF EXISTS xaridlar")
  #  con.commit()

  #  print("\n=== xaridlar jadvali butunlay o'chirildi (DROP TABLE) ===")

    # Endi xaridlar jadvalidan SELECT qilsak xatolik beradi:
 #   try:
  #      cur.execute("SELECT * FROM xaridlar")
  #  except sq.OperationalError as e:
   #     print(f"Xatolik: {e}")  # "no such table: xaridlar"

    # users jadvalini ham o'chiramiz
   # cur.execute("DROP TABLE IF EXISTS users")
   # con.commit()
   # print("users jadvali ham o'chirildi")
