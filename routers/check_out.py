from flask import Blueprint, render_template, request, redirect, url_for, flash,session
from cs50 import SQL

checkout_route = Blueprint("checkout_route", __name__, template_folder="templates", static_folder="static")

db = SQL("sqlite:///cillex.db")

@checkout_route.route("/checkout", methods=["GET","POST"]) 
def checkout():
    if request.method == "GET":

        if session.get("cart"):
            cart = []
            for dic in session["cart"]:
                
                cart.append(dic.get("id"))
            
        else:
            session["cart"] =[]
            cart_items = session["cart"]
            return redirect("shop")
        

        try:
            cart_items = db.execute("select * from items where id in (?);",cart)
            count = 0

            for item in cart_items:
         
                cart_items[count]["qty"] = session["cart"][count].get("qty")
                cart_items[count]["total"] = item.get("price") * item.get("qty")
                count += 1       
        except:
        
            pass

        totalamount = 0    
        for item in cart_items:
            totalamount += item.get("total")
                 

        try:
            user_info = db.execute("select * from users where id = ?;",session["user_id"])
        except:
            pass



        return render_template("checkout.html",cart = cart_items,userinfo=user_info[0],totalamount=totalamount)  

    else:
        cart = []
        for dic in session["cart"]:
            
            cart.append(dic.get("id"))

        try:
            cart_items = db.execute("select * from items where id in (?);",cart)
            count = 0

            for item in cart_items:
         
                cart_items[count]["qty"] = session["cart"][count].get("qty")
                cart_items[count]["total"] = item.get("price") * item.get("qty")
                count += 1       
        except:
        
            pass

        totalamount = 0    
        for item in cart_items:
            totalamount += item.get("total")

        user_name = request.form.get("user_name")
        user_phone = request.form.get("user_phone")
        user_address = request.form.get("user_address")
        try:
          order_id=  db.execute("insert into orders(user_id,name,number,net_total) values(?,?,?,?);",session["user_id"],user_name,user_phone,totalamount)
          print(order_id)
          for item in cart_items:
              db.execute("insert into order_items(order_id,item_id,price,qty,total) values(?,?,?,?,?);",order_id,item.get("id"),item.get("price"),item.get("qty"),item.get("total"))
          session["cart"] = []
          flash("Order Placed Successfully")
          return redirect("/")
        except:
            pass
            print("error")
            

        return redirect("/checkout")