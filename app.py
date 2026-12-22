from flask import Flask,jsonify
import os
app=Flask(_name_)
#Grocery products
products=[
     {"id":1, "name": "Rice", "price": 60},
     {"id":2, "name": "Milk", "price": 30},
     {"id":3, "name": "Sugar", "price": 45},
     {"id":4, "name": "tomatos", "price": 40},
     {"id":5, "name": "potatoes", "price": 25},
]
cart = []
orders = []
#Home page
@app.route("/")
def home():
   return " " "
   <h1>ONLINE GROCERY DELIVERY</h1>   
   <h2>Welcome to Grocery Store</h2>
   <p>Python Flask Cloud Application</p>
  <a href="/cart ">View Cart</a><br><br>
   <a href="/order">Place order</a> " " "

#View products
@app.route("/products")
def add_cart():
     cart.append(product[0])
     return jsonify({"message": "Rice added to cart", "cart": cart})
#place order
@app.route("/orders")
def place_order():
   if not cart:
       return jsonify({"message": "cart is empty"})
       total = sum(item["price"] for item in cart)
       order = {"order_id": len(orders)+1,"total" : total,
       "status": "Order Confirmed" }
       orders.append(order)cart.clear()
       return jsonify(order)
#run application
if __name__== "__main__":
      app.run(host="0.0.0.0",port=int(os.environ.get("port",5000)))

