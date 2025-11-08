from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from .models import db, User, Job

admin_bp = Blueprint("admin", __name__)

def admin_required():
    return current_user.is_authenticated and current_user.role == "admin"

@admin_bp.route("/panel")
@login_required
def panel():
    if not admin_required():
        flash("Admin access required.", "warning")
        return redirect(url_for("main.index"))
    users = User.query.order_by(User.id.desc()).all()
    jobs = Job.query.order_by(Job.created_at.desc()).all()
    return render_template("admin.html", users=users, jobs=jobs)

@admin_bp.route("/users/<int:user_id>/delete", methods=["POST"])
@login_required
def delete_user(user_id):
    if not admin_required():
        flash("Admin access required.", "warning")
        return redirect(url_for("main.index"))
    user = User.query.get_or_404(user_id)
    if user.role == "admin":
        flash("Cannot delete admin.", "danger")
        return redirect(url_for("admin.panel"))
    db.session.delete(user)
    db.session.commit()
    flash("User deleted.", "info")
    return redirect(url_for("admin.panel"))
