from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from .models import db, Job
from .forms import JobForm

employer_bp = Blueprint("employer", __name__)

def employer_required():
    return current_user.is_authenticated and current_user.role == "employer"

@employer_bp.route("/dashboard")
@login_required
def dashboard():
    if not employer_required():
        flash("Employer access required.", "warning")
        return redirect(url_for("main.index"))
    jobs = Job.query.filter_by(employer_id=current_user.id).order_by(Job.created_at.desc()).all()
    return render_template("dashboard.html", jobs=jobs)

@employer_bp.route("/jobs/new", methods=["GET", "POST"])
@login_required
def post_job():
    if not employer_required():
        flash("Employer access required.", "warning")
        return redirect(url_for("main.index"))
    form = JobForm()
    if form.validate_on_submit():
        job = Job(
            title=form.title.data, company=form.company.data, location=form.location.data,
            category=form.category.data, salary=form.salary.data, description=form.description.data,
            employer_id=current_user.id
        )
        db.session.add(job)
        db.session.commit()
        flash("Job posted!", "success")
        return redirect(url_for("employer.dashboard"))
    return render_template("post_job.html", form=form)

@employer_bp.route("/jobs/<int:job_id>/delete", methods=["POST"])
@login_required
def delete_job(job_id):
    if not employer_required():
        flash("Employer access required.", "warning")
        return redirect(url_for("main.index"))
    job = Job.query.get_or_404(job_id)
    if job.employer_id != current_user.id:
        flash("You can only delete your own jobs.", "danger")
        return redirect(url_for("employer.dashboard"))
    db.session.delete(job)
    db.session.commit()
    flash("Job deleted.", "info")
    return redirect(url_for("employer.dashboard"))
