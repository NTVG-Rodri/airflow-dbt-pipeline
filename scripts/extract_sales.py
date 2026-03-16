import psycopg2
from datetime import datetime
import random


def extract_and_load():
    products = ['laptop', 'monitor', 'keyboard', 'mouse', 'headphones']

    conn = psycopg2.connect(
        host='postgres-dwh',
        database='dwh',
        user='dwh_user',
        password='dwh_pass'
    )
    cur = conn.cursor()

    for i in range(10):
        product = random.choice(products)
        amount = round(random.uniform(50, 2000), 2)
        date = datetime.today().strftime('%Y-%m-%d')

        cur.execute(
            "INSERT INTO ventas (product, amount, date) VALUES (%s, %s, %s)",
            (product, amount, date)
        )

    conn.commit()
    cur.close()
    conn.close()