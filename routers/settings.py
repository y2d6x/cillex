from flask import Blueprint, render_template, request, redirect, flash
from cs50 import SQL

settings_route = Blueprint("settings_route", __name__, template_folder="templates", static_folder="static") 
db = SQL("sqlite:///cillex.db")

@settings_route.route("/adminmanagement/settings", methods=["GET","POST"])
def settings():
    if request.method == "GET":
        # here we fetch all users from the database
        users = db.execute("SELECT * FROM users")
        return render_template("admin_settings.html", users=users)

    elif request.method == "POST":
        # here we delete a user from the database
        user_id = request.form.get("user_id")
        if user_id:
            try:
                db.execute("DELETE FROM users WHERE id = ?", user_id)
                flash("This user has been deleted successfully!", "success")
            except Exception as e:
                flash(f"Error deleting user: {e}", "danger")
        else:
            flash("No user ID provided for deletion.", "warning")
        
        return redirect("/adminmanagement/settings")
        
        
