from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, url_for

from app import db
from app.models import Contract, House, Tenant


bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    house_count = House.query.count()
    tenant_count = Tenant.query.count()
    contract_count = Contract.query.count()
    return render_template(
        "index.html",
        house_count=house_count,
        tenant_count=tenant_count,
        contract_count=contract_count,
    )


@bp.route("/houses", methods=["GET", "POST"])
def houses():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        address = request.form.get("address", "").strip()
        area_raw = request.form.get("area")
        monthly_rent_raw = request.form.get("monthly_rent")
        status = request.form.get("status", "空置")

        if not name or not address:
            flash("请填写房屋名称和详细地址", "error")
        else:
            try:
                area = float(area_raw)
                monthly_rent = float(monthly_rent_raw)
            except (TypeError, ValueError):
                flash("面积和月租金必须为数字", "error")
            else:
                if area <= 0 or monthly_rent < 0:
                    flash("面积需大于0，月租金不可为负", "error")
                else:
                    house = House(
                        name=name,
                        address=address,
                        area=area,
                        monthly_rent=monthly_rent,
                        status=status,
                    )
                    db.session.add(house)
                    db.session.commit()
                    flash("房屋信息已保存", "success")
                    return redirect(url_for("main.houses"))

    houses = House.query.order_by(House.id.desc()).all()
    return render_template("houses.html", houses=houses)


@bp.route("/houses/<int:house_id>/delete", methods=["POST"])
def delete_house(house_id):
    house = House.query.get_or_404(house_id)
    if house.contracts:
        flash("该房屋存在关联合同，无法删除", "error")
    else:
        db.session.delete(house)
        db.session.commit()
        flash("房屋已删除", "success")
    return redirect(url_for("main.houses"))


@bp.route("/tenants", methods=["GET", "POST"])
def tenants():
    if request.method == "POST":
        name = request.form.get("name")
        phone = request.form.get("phone")
        id_number = request.form.get("id_number")

        if not all([name, phone, id_number]):
            flash("请完整填写租客信息", "error")
        else:
            existing = Tenant.query.filter_by(id_number=id_number).first()
            if existing:
                flash("该租客身份证号已存在", "error")
            else:
                tenant = Tenant(name=name, phone=phone, id_number=id_number)
                db.session.add(tenant)
                db.session.commit()
                flash("租客信息已保存", "success")
                return redirect(url_for("main.tenants"))

    tenants = Tenant.query.order_by(Tenant.id.desc()).all()
    return render_template("tenants.html", tenants=tenants)


@bp.route("/tenants/<int:tenant_id>/delete", methods=["POST"])
def delete_tenant(tenant_id):
    tenant = Tenant.query.get_or_404(tenant_id)
    if tenant.contracts:
        flash("该租客存在关联合同，无法删除", "error")
    else:
        db.session.delete(tenant)
        db.session.commit()
        flash("租客已删除", "success")
    return redirect(url_for("main.tenants"))


@bp.route("/contracts", methods=["GET", "POST"])
def contracts():
    houses = House.query.order_by(House.name.asc()).all()
    tenants = Tenant.query.order_by(Tenant.name.asc()).all()

    if request.method == "POST":
        house_id_raw = request.form.get("house_id")
        tenant_id_raw = request.form.get("tenant_id")
        start_date_raw = request.form.get("start_date")
        end_date_raw = request.form.get("end_date")
        monthly_rent_raw = request.form.get("monthly_rent")

        if not all([house_id_raw, tenant_id_raw, start_date_raw, end_date_raw, monthly_rent_raw]):
            flash("请完整填写合同信息", "error")
        else:
            try:
                house_id = int(house_id_raw)
                tenant_id = int(tenant_id_raw)
                monthly_rent = float(monthly_rent_raw)
            except ValueError:
                flash("房屋、租客和月租金输入不正确", "error")
                return redirect(url_for("main.contracts"))

            if monthly_rent < 0:
                flash("月租金不可为负", "error")
                return redirect(url_for("main.contracts"))

            try:
                start_date = datetime.strptime(start_date_raw, "%Y-%m-%d").date()
                end_date = datetime.strptime(end_date_raw, "%Y-%m-%d").date()
            except ValueError:
                flash("日期格式不正确，应为 YYYY-MM-DD", "error")
                return redirect(url_for("main.contracts"))

            if end_date <= start_date:
                flash("合同结束日期必须晚于开始日期", "error")
            else:
                contract = Contract(
                    house_id=house_id,
                    tenant_id=tenant_id,
                    start_date=start_date,
                    end_date=end_date,
                    monthly_rent=monthly_rent,
                )
                db.session.add(contract)

                house = House.query.get(house_id)
                if house:
                    house.status = "已出租"

                db.session.commit()
                flash("合同信息已保存", "success")
                return redirect(url_for("main.contracts"))

    contracts = (
        Contract.query.order_by(Contract.start_date.desc())
        .join(House)
        .join(Tenant)
        .all()
    )
    return render_template(
        "contracts.html",
        contracts=contracts,
        houses=houses,
        tenants=tenants,
    )


@bp.route("/contracts/<int:contract_id>/delete", methods=["POST"])
def delete_contract(contract_id):
    contract = Contract.query.get_or_404(contract_id)
    house = contract.house
    if house and len(house.contracts) == 1:
        house.status = "空置"

    db.session.delete(contract)
    db.session.commit()

    flash("合同已删除", "success")
    return redirect(url_for("main.contracts"))
