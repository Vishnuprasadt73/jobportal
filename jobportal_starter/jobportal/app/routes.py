from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import current_user
from sqlalchemy import or_
from .models import db, Job, Application
from .forms import ApplicationForm

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    q = request.args.get("q", "").strip()
    location = request.args.get("location", "").strip()
    company = request.args.get("company", "").strip()
    category = request.args.get("category", "").strip()

    query = Job.query
    if q:
        like = f"%{q}%"
        query = query.filter(or_(Job.title.ilike(like), Job.description.ilike(like)))
    if location:
        query = query.filter(Job.location.ilike(f"%{location}%"))
    if company:
        query = query.filter(Job.company.ilike(f"%{company}%"))
    if category:
        query = query.filter(Job.category.ilike(f"%{category}%"))

    jobs = query.order_by(Job.created_at.desc()).all()
    return render_template("index.html", jobs=jobs, args=request.args)

@main_bp.route("/jobs/<int:job_id>", methods=["GET", "POST"])
def job_detail(job_id):
    job = Job.query.get_or_404(job_id)
    form = ApplicationForm()
    applied = False
    if current_user.is_authenticated:
        applied = Application.query.filter_by(user_id=current_user.id, job_id=job.id).first() is not None

    if form.validate_on_submit():
        if not current_user.is_authenticated or current_user.role != "jobseeker":
            flash("You must be logged in as a job seeker to apply.", "warning")
            return redirect(url_for("auth.login"))
        if applied:
            flash("You already applied for this job.", "info")
        else:
            app = Application(user_id=current_user.id, job_id=job.id,
                              resume_url=form.resume_url.data, cover_letter=form.cover_letter.data)
            db.session.add(app)
            db.session.commit()
            flash("Application submitted!", "success")
            return redirect(url_for("main.job_detail", job_id=job.id))
    return render_template("job_detail.html", job=job, form=form, applied=applied)
