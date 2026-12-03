from fastapi import FastAPI
import mysql.connector

app = FastAPI()


db_config = {
    "host": "localhost",
    "user": "root",
    "password": "Ahmed258#", 
    "database": "PredictiStock"
}

@app.get("/")
def home():
    return {"message": "مرحباً بك في نظام PredictiStock!"}

@app.get("/customers")
def get_customers():
    try:
        
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True) 
        
       
        cursor.execute("SELECT name, phone, city FROM Customers;")
        customers = cursor.fetchall()
        
        
        cursor.close()
        conn.close()
        
        return {"status": "success", "data": customers}
    
    except Exception as e:
        return {"status": "error", "message": str(e)}

    
    
@app.get("/products")
def get_products():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        
        # استعلام المنتجات
        cursor.execute("SELECT name, category, price, stock_quantity FROM Products;")
        products = cursor.fetchall()
        
        cursor.close()
        conn.close()
        return {"status": "success", "data": products}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/sales")
def get_sales():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        
        # استعلام المبيعات (مع ربط اسم العميل)
        cursor.execute("""
            SELECT Sales.sale_id, Customers.name AS customer_name, Sales.total_amount, Sales.sale_date 
            FROM Sales 
            JOIN Customers ON Sales.customer_id = Customers.customer_id;
        """)
        sales = cursor.fetchall()
        
        cursor.close()
        conn.close()
        return {"status": "success", "data": sales}
    except Exception as e:
        return {"status": "error", "message": str(e)}
        print(e)
