
import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import hashlib
import io

APP_DIR = Path(__file__).parent
DATA_DIR = APP_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
PT = ZoneInfo("America/Los_Angeles")

def now_pt():
    return datetime.now(PT)

def today_pt():
    return now_pt().date().isoformat()

def day_name(date_str):
    try:
        return pd.to_datetime(date_str).day_name()
    except Exception:
        return ""

FILES = {
    "products": DATA_DIR / "products.csv",
    "users": DATA_DIR / "users.csv",
    "sales": DATA_DIR / "sales.csv",
    "sale_items": DATA_DIR / "sale_items.csv",
    "bathroom": DATA_DIR / "bathroom_entries.csv",
    "customer": DATA_DIR / "customer_count_entries.csv",
    "change": DATA_DIR / "change_given_entries.csv",
    "purchases_refunds": DATA_DIR / "purchases_refunds.csv",
    "inventory_received": DATA_DIR / "inventory_received.csv",
    "day_close": DATA_DIR / "day_close.csv",
    "cumulative_activity": DATA_DIR / "cumulative_activity.csv",
    "coin_adjustments": DATA_DIR / "coin_adjustments.csv",
}

TRANSLATIONS = {
    "English": {
        "app_title": "EZ Coin Laundry App",
        "login_english": "Login English",
        "login_spanish": "Login Spanish",
        "username": "Username",
        "password": "Password",
        "login": "Login",
        "logout": "Logout",
        "menu": "Main Menu",
        "return_menu": "Return to Menu",
        "language": "Language",
        "date": "Date",
        "sales": "Sales",
        "customer_count": "Customer Count",
        "bathroom_entries": "Bathroom Entries",
        "change_given": "Change Given",
        "purchases_refunds": "Purchases and Refunds",
        "daily_overview": "Daily Overview",
        "close_day": "Close Day",
        "admin": "Admin",
        "reports": "Reports",
        "done": "Done",
        "save": "Save",
        "cancel_sale": "Cancel Sale",
        "back_edit": "Back to Edit",
        "confirm_sale": "Confirm / Save Sale",
        "sale_saved": "Sale saved",
        "total_collected": "Total collected",
        "type": "Type",
        "comment": "Comment",
        "notes": "Notes",
    },
    "Spanish": {
        "app_title": "Aplicación EZ Coin Laundry",
        "login_english": "Entrar en Inglés",
        "login_spanish": "Entrar en Español",
        "username": "Usuario",
        "password": "Contraseña",
        "login": "Entrar",
        "logout": "Cerrar sesión",
        "menu": "Menú Principal",
        "return_menu": "Volver al Menú",
        "language": "Idioma",
        "date": "Fecha",
        "sales": "Ventas",
        "customer_count": "Conteo de Clientes",
        "bathroom_entries": "Entradas de Baño",
        "change_given": "Cambio Entregado",
        "purchases_refunds": "Compras y Reembolsos",
        "daily_overview": "Resumen Diario",
        "close_day": "Cerrar Día",
        "admin": "Admin",
        "reports": "Reportes",
        "done": "Listo",
        "save": "Guardar",
        "cancel_sale": "Cancelar Venta",
        "back_edit": "Volver a Editar",
        "confirm_sale": "Confirmar / Guardar Venta",
        "sale_saved": "Venta guardada",
        "total_collected": "Total cobrado",
        "type": "Tipo",
        "comment": "Comentario",
        "notes": "Notas",
    },
}

def tr(key):
    lang = st.session_state.get("language", "English")
    return TRANSLATIONS.get(lang, TRANSLATIONS["English"]).get(key, key)

def hash_pw(pw):
    return hashlib.sha256(pw.encode("utf-8")).hexdigest()

def init_csv(path, columns, rows=None):
    if not path.exists():
        pd.DataFrame(rows or [], columns=columns).to_csv(path, index=False)

def seed_data():
    init_csv(FILES["products"], ["product_name", "category", "price", "units_per_case", "active"], [
        ["Tide polvo", "Product", 2.50, 12, True],
        ["Roma", "Product", 2.50, 12, True],
        ["Ariel", "Product", 2.50, 12, True],
        ["Tide 10oz", "Product", 2.50, 12, True],
        ["Gain 10oz", "Product", 2.50, 12, True],
        ["Tide Grande", "Product", 7.50, 6, True],
        ["Gain Grande", "Product", 7.50, 6, True],
        ["Tide 24", "Product", 6.50, 6, True],
        ["Awesome", "Product", 2.50, 12, True],
        ["Suaveltel Sheet", "Product", 2.50, 12, True],
        ["Gain Sheet", "Product", 2.50, 12, True],
        ["Downey Grande", "Product", 4.00, 9, True],
        ["Downey Intense", "Product", 2.50, 12, True],
        ["Suavitel azul", "Product", 2.50, 12, True],
        ["Suavitel Sol", "Product", 2.50, 12, True],
        ["Clorox", "Product", 2.50, 12, True],
        ["Soillove", "Product", 2.50, 12, True],
        ["Bag", "Other", 1.00, 100, True],
        ["Soda", "Beverages", 1.50, 24, True],
        ["Water", "Beverages", 1.25, 24, True],
    ])
    init_csv(FILES["users"], ["username", "password_hash", "role", "display_name", "active"], [
        ["admin", hash_pw("admin123"), "admin", "Administrator", True],
        ["editor", hash_pw("editor123"), "editor", "Editor", True],
        ["viewer", hash_pw("viewer123"), "viewer", "Viewer", True],
    ])
    init_csv(FILES["sales"], ["sale_id", "date", "timestamp_pt", "user", "subtotal", "status"])
    init_csv(FILES["sale_items"], ["sale_id", "date", "timestamp_pt", "user", "product_name", "category", "qty", "unit_price", "line_total", "status"])
    init_csv(FILES["bathroom"], ["entry_id", "date", "timestamp_pt", "user", "bathroom_count", "line_total", "status"])
    init_csv(FILES["customer"], ["entry_id", "date", "timestamp_pt", "user", "customer_count", "status"])
    init_csv(FILES["change"], ["entry_id", "date", "timestamp_pt", "user", "amount", "status"])
    init_csv(FILES["purchases_refunds"], [
        "entry_id", "date", "timestamp_pt", "user", "type", "category", "purchase_description",
        "machine_number", "customer_name", "customer_phone", "issue_code", "issue_description",
        "comment", "amount", "receipt_path", "status"
    ])
    init_csv(FILES["inventory_received"], ["entry_id", "date", "timestamp_pt", "user", "product_name", "cases_received", "units_per_case", "units_added", "status"])
    init_csv(FILES["coin_adjustments"], ["entry_id", "date", "timestamp_pt", "user", "adjustment_type", "amount", "notes", "status"])
    init_csv(FILES["day_close"], [
        "date", "day_of_week", "closed_timestamp_pt", "closed_by", "product_sales", "products_sold_count", "bathroom_sales",
        "total_sales", "customer_count", "change_given", "purchases", "refunds", "starting_cash",
        "money_on_hand", "coin_adjustment_total", "expected_money_on_hand", "over_short", "notes", "status"
    ])
    init_csv(FILES["cumulative_activity"], [
        "date", "day_of_week", "product_sales", "products_sold_count", "bathroom", "total_sales",
        "customer_count", "change_given"
    ])

def read_csv(name):
    return pd.read_csv(FILES[name])

def write_csv(name, df):
    df.to_csv(FILES[name], index=False)

def append_row(name, row):
    df = read_csv(name)
    df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    write_csv(name, df)

def next_id(prefix):
    return f"{prefix}_{now_pt().strftime('%Y%m%d%H%M%S%f')}"

def current_user():
    return st.session_state.get("user")

def current_role():
    return st.session_state.get("role", "viewer")

def can_edit():
    return current_role() in ["admin", "editor"]

def admin_only():
    return current_role() == "admin"

def is_day_closed(date_str):
    close_df = read_csv("day_close")
    if close_df.empty:
        return False
    return not close_df[(close_df["date"] == date_str) & (close_df["status"] == "Closed")].empty

def save_login_state(user_row, lang=None):
    st.session_state["authenticated"] = True
    st.session_state["user"] = user_row["username"]
    st.session_state["display_name"] = user_row.get("display_name", user_row["username"])
    st.session_state["role"] = user_row["role"]
    if lang:
        st.session_state["language"] = lang

def logout():
    for k in ["authenticated", "user", "display_name", "role"]:
        st.session_state.pop(k, None)
    st.session_state["page"] = "login"

def header():
    c1, c2, c3 = st.columns([2,1,1])
    with c1:
        st.title(tr("app_title"))
        st.caption(f"{tr('date')}: {today_pt()} | PT: {now_pt().strftime('%I:%M:%S %p')}")
    with c2:
        current = st.session_state.get("language", "English")
        selection = st.selectbox(tr("language"), ["English", "Spanish"], index=0 if current == "English" else 1)
        st.session_state["language"] = selection
    with c3:
        if st.session_state.get("authenticated"):
            st.write(f"Role: {current_role()}")
            if st.button(tr("logout"), use_container_width=True):
                logout()
                st.rerun()
    st.divider()

def goto(page):
    st.session_state["page"] = page
    st.rerun()

def return_to_menu():
    if st.button(tr("return_menu")):
        goto("menu")

def today_df(name):
    df = read_csv(name)
    return df[df["date"] == today_pt()] if not df.empty else df

def compute_daily_summary(date_str):
    sales_items = read_csv("sale_items")
    sales_items = sales_items[(sales_items["date"] == date_str) & (sales_items["status"] != "Void")]
    bathroom = read_csv("bathroom")
    bathroom = bathroom[(bathroom["date"] == date_str) & (bathroom["status"] != "Void")]
    customer = read_csv("customer")
    customer = customer[(customer["date"] == date_str) & (customer["status"] != "Void")]
    change = read_csv("change")
    change = change[(change["date"] == date_str) & (change["status"] != "Void")]
    pr = read_csv("purchases_refunds")
    pr = pr[(pr["date"] == date_str) & (pr["status"] != "Void")]
    coin = read_csv("coin_adjustments")
    coin = coin[(coin["date"] == date_str) & (coin["status"] != "Void")]

    product_sales = round(float(sales_items["line_total"].sum()) if not sales_items.empty else 0.0, 2)
    products_sold_count = int(sales_items["qty"].sum()) if not sales_items.empty else 0
    bathroom_sales = round(float(bathroom["line_total"].sum()) if not bathroom.empty else 0.0, 2)
    total_sales = round(product_sales + bathroom_sales, 2)
    customer_count = int(customer["customer_count"].sum()) if not customer.empty else 0
    change_given = round(float(change["amount"].sum()) if not change.empty else 0.0, 2)
    purchases = round(float(pr.loc[pr["type"] == "Purchase", "amount"].sum()) if not pr.empty else 0.0, 2)
    refunds = round(float(pr.loc[pr["type"] == "Refund", "amount"].sum()) if not pr.empty else 0.0, 2)
    coin_adjustment_total = round(float(coin["amount"].sum()) if not coin.empty else 0.0, 2)

    return {
        "date": date_str,
        "day_of_week": day_name(date_str),
        "product_sales": product_sales,
        "products_sold_count": products_sold_count,
        "bathroom": bathroom_sales,
        "bathroom_sales": bathroom_sales,
        "total_sales": total_sales,
        "customer_count": customer_count,
        "change_given": change_given,
        "purchases": purchases,
        "refunds": refunds,
        "coin_adjustment_total": coin_adjustment_total,
    }

def flash():
    msg = st.session_state.pop("flash_message", None)
    if msg:
        st.success(msg)

def login_page():
    st.subheader("Select language / Seleccione idioma")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("Login English", use_container_width=True):
            st.session_state["language"] = "English"
    with c2:
        if st.button("Login Spanish", use_container_width=True):
            st.session_state["language"] = "Spanish"

    users = read_csv("users")
    username = st.text_input(tr("username"))
    password = st.text_input(tr("password"), type="password")
    if st.button(tr("login"), use_container_width=True):
        row = users[(users["username"] == username) & (users["active"] == True)]
        if row.empty:
            st.error("Invalid login")
        else:
            row = row.iloc[0]
            if row["password_hash"] == hash_pw(password):
                save_login_state(row)
                goto("menu")
            else:
                st.error("Invalid login")
    st.info("Demo users: admin/admin123, editor/editor123, viewer/viewer123")

def main_menu():
    st.subheader(tr("menu"))
    cols = st.columns(3)
    buttons = [
        (tr("sales"), "sales"),
        (tr("customer_count"), "customer"),
        (tr("bathroom_entries"), "bathroom"),
        (tr("change_given"), "change"),
        (tr("purchases_refunds"), "purchases_refunds"),
        (tr("daily_overview"), "daily_overview"),
    ]
    for i, (label, key) in enumerate(buttons):
        with cols[i % 3]:
            if st.button(label, use_container_width=True):
                goto(key)
    cols2 = st.columns(3)
    with cols2[0]:
        if can_edit() and st.button(tr("close_day"), use_container_width=True):
            goto("close_day")
    with cols2[1]:
        if admin_only() and st.button(tr("admin"), use_container_width=True):
            goto("admin")
    with cols2[2]:
        if st.button(tr("reports"), use_container_width=True):
            goto("reports")

def sales_page():
    if is_day_closed(today_pt()):
        st.warning("Day is closed. Admin can reopen the day.")
        return_to_menu()
        return

    st.subheader(tr("sales"))
    products = read_csv("products")
    products = products[products["active"] == True]
    categories = ["Product", "Beverages", "Other"]
    selected_cat = st.radio("Category", categories, horizontal=True)
    filtered = products[products["category"] == selected_cat].copy()

    if "draft_sale" not in st.session_state:
        st.session_state["draft_sale"] = []

    for _, row in filtered.iterrows():
        pname = row["product_name"]
        key = f"qty_{pname}"
        if key not in st.session_state:
            st.session_state[key] = 0
        c1, c2, c3, c4 = st.columns([5,1,1,1])
        with c1:
            st.write(f"{pname} — ${float(row['price']):,.2f}")
        with c2:
            if st.button("-", key=f"minus_{pname}", use_container_width=True):
                st.session_state[key] = max(0, int(st.session_state[key]) - 1)
        with c3:
            st.number_input("qty", min_value=0, step=1, key=key, label_visibility="collapsed")
        with c4:
            if st.button("+", key=f"plus_{pname}", use_container_width=True):
                st.session_state[key] = int(st.session_state[key]) + 1

    c1, c2 = st.columns(2)
    with c1:
        if st.button(tr("done"), use_container_width=True):
            sale = []
            for _, row in products.iterrows():
                q = int(st.session_state.get(f"qty_{row['product_name']}", 0))
                if q > 0:
                    sale.append({
                        "product_name": row["product_name"],
                        "category": row["category"],
                        "qty": q,
                        "unit_price": float(row["price"]),
                        "line_total": round(q * float(row["price"]), 2),
                    })
            if not sale:
                st.warning("No quantities selected.")
            else:
                st.session_state["draft_sale"] = sale
                goto("sale_summary")
    with c2:
        return_to_menu()

def sale_summary_page():
    st.subheader("Sale Summary")
    draft = st.session_state.get("draft_sale", [])
    if not draft:
        st.info("No draft sale found.")
        return_to_menu()
        return
    df = pd.DataFrame(draft)
    st.dataframe(df, use_container_width=True, hide_index=True)
    total = round(float(df["line_total"].sum()), 2)
    st.metric("Total to collect", f"${total:,.2f}")
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button(tr("confirm_sale"), use_container_width=True):
            sale_id = next_id("sale")
            ts = now_pt().isoformat()
            append_row("sales", {
                "sale_id": sale_id, "date": today_pt(), "timestamp_pt": ts,
                "user": current_user(), "subtotal": total, "status": "Open"
            })
            for item in draft:
                append_row("sale_items", {
                    "sale_id": sale_id, "date": today_pt(), "timestamp_pt": ts, "user": current_user(),
                    "product_name": item["product_name"], "category": item["category"], "qty": item["qty"],
                    "unit_price": item["unit_price"], "line_total": item["line_total"], "status": "Open"
                })
            for _, row in read_csv("products").iterrows():
                st.session_state[f"qty_{row['product_name']}"] = 0
            st.session_state["draft_sale"] = []
            st.session_state["flash_message"] = f"{tr('sale_saved')} • {tr('total_collected')}: ${total:,.2f}"
            goto("menu")
    with c2:
        if st.button(tr("back_edit"), use_container_width=True):
            goto("sales")
    with c3:
        if st.button(tr("cancel_sale"), use_container_width=True):
            st.session_state["draft_sale"] = []
            goto("sales")

def customer_page():
    st.subheader(tr("customer_count"))
    if is_day_closed(today_pt()):
        st.warning("Day is closed. Admin can reopen the day.")
        return_to_menu()
        return

    # Keep the widget value and the editable counter separate.
    # Streamlit does not allow changing a widget-backed session key
    # after the widget has been created in the same run.
    st.session_state.setdefault("customer_increment", 0)

    c1, c2, c3 = st.columns([1,1,1])
    with c1:
        if st.button("-", use_container_width=True):
            st.session_state["customer_increment"] = max(0, int(st.session_state.get("customer_increment", 0)) - 1)
    with c2:
        st.number_input(
            "count",
            min_value=0,
            step=1,
            key="customer_increment",
            label_visibility="collapsed"
        )
    with c3:
        if st.button("+", key="cust_plus", use_container_width=True):
            st.session_state["customer_increment"] = int(st.session_state.get("customer_increment", 0)) + 1

    if st.button(tr("save"), use_container_width=True):
        count_to_save = int(st.session_state.get("customer_increment", 0))
        append_row("customer", {
            "entry_id": next_id("cust"),
            "date": today_pt(),
            "timestamp_pt": now_pt().isoformat(),
            "user": current_user(),
            "customer_count": count_to_save,
            "status": "Open",
        })
        st.session_state["customer_increment"] = 0
        st.session_state["flash_message"] = "Saved"
        goto("menu")

    return_to_menu()

def bathroom_page():
    st.subheader(tr("bathroom_entries"))
    if is_day_closed(today_pt()):
        st.warning("Day is closed. Admin can reopen the day.")
        return_to_menu()
        return
    cnt = st.number_input("Bathroom count", min_value=1, step=1, value=1)
    if st.button(tr("save"), use_container_width=True):
        append_row("bathroom", {
            "entry_id": next_id("bath"), "date": today_pt(), "timestamp_pt": now_pt().isoformat(),
            "user": current_user(), "bathroom_count": int(cnt), "line_total": float(cnt), "status": "Open",
        })
        st.success("Saved")
    return_to_menu()

def change_page():
    st.subheader(tr("change_given"))
    if is_day_closed(today_pt()):
        st.warning("Day is closed. Admin can reopen the day.")
        return_to_menu()
        return
    amount = st.number_input("Amount", min_value=0.0, step=0.25, value=0.0)
    if st.button(tr("save"), use_container_width=True):
        append_row("change", {
            "entry_id": next_id("chg"), "date": today_pt(), "timestamp_pt": now_pt().isoformat(),
            "user": current_user(), "amount": round(float(amount), 2), "status": "Open",
        })
        st.success("Saved")
    return_to_menu()

def purchases_refunds_page():
    st.subheader(tr("purchases_refunds"))
    if is_day_closed(today_pt()):
        st.warning("Day is closed. Admin can reopen the day.")
        return_to_menu()
        return
    entry_type = st.selectbox(tr("type"), ["Purchase", "Refund"])
    if entry_type == "Purchase":
        category = st.selectbox("Category", ["Toilet paper", "Bleach", "Cleaning supplies", "Clean rags", "Other"])
        purchase_description = st.text_input("Purchase description") if category == "Other" else ""
        amount = st.number_input("Amount", min_value=0.0, step=0.01, value=0.0)
        receipt_file = st.file_uploader("Add receipt (optional)", type=["png", "jpg", "jpeg", "pdf"])
        if st.button(tr("save"), use_container_width=True):
            receipt_path = ""
            if receipt_file is not None:
                receipts_dir = DATA_DIR / "receipts"
                receipts_dir.mkdir(exist_ok=True)
                receipt_path = str(receipts_dir / f"{next_id('receipt')}_{receipt_file.name}")
                with open(receipt_path, "wb") as f:
                    f.write(receipt_file.getbuffer())
            append_row("purchases_refunds", {
                "entry_id": next_id("pr"), "date": today_pt(), "timestamp_pt": now_pt().isoformat(), "user": current_user(),
                "type": "Purchase", "category": category, "purchase_description": purchase_description,
                "machine_number": "", "customer_name": "", "customer_phone": "", "issue_code": "",
                "issue_description": "", "comment": "", "amount": round(float(amount), 2),
                "receipt_path": receipt_path, "status": "Open",
            })
            st.success("Saved")
    else:
        machine_number = st.text_input("Machine number")
        customer_name = st.text_input("Name of customer")
        customer_phone = st.text_input("Customer phone number")
        issue_code = st.text_input("Issue code (optional)")
        issue_description = st.selectbox("Issue description", ["Too many clothes", "Too much soap", "Drained too quickly", "Did not spin", "Not enough water"])
        comment = st.text_area(tr("comment"))
        amount = st.number_input("Amount refunded", min_value=0.0, step=0.01, value=0.0)
        if st.button(tr("save"), use_container_width=True):
            append_row("purchases_refunds", {
                "entry_id": next_id("pr"), "date": today_pt(), "timestamp_pt": now_pt().isoformat(), "user": current_user(),
                "type": "Refund", "category": "", "purchase_description": "", "machine_number": machine_number,
                "customer_name": customer_name, "customer_phone": customer_phone, "issue_code": issue_code,
                "issue_description": issue_description, "comment": comment, "amount": round(float(amount), 2),
                "receipt_path": "", "status": "Open",
            })
            st.success("Saved")
    return_to_menu()

def daily_overview_page():
    st.subheader(tr("daily_overview"))
    summary = compute_daily_summary(today_pt())
    df = pd.DataFrame([{
        "Date": summary["date"],
        "Day of the Week": summary["day_of_week"],
        "Product Sales ($)": summary["product_sales"],
        "Products Sold (count)": summary["products_sold_count"],
        "Bathroom": summary["bathroom"],
        "Total Sales ($)": summary["total_sales"],
        "Customer Count": summary["customer_count"],
        "Change Given": summary["change_given"],
    }])
    st.dataframe(df, use_container_width=True, hide_index=True)
    return_to_menu()

def close_day_page():
    if not can_edit():
        st.warning("Not authorized.")
        return_to_menu()
        return
    st.subheader(tr("close_day"))
    summary = compute_daily_summary(today_pt())
    c1, c2 = st.columns(2)
    with c1:
        starting_cash = st.number_input("Starting Cash", min_value=0.0, step=0.01, value=0.0)
        money_on_hand = st.number_input("Money on Hand", min_value=0.0, step=0.01, value=0.0)
    with c2:
        notes = st.text_area(tr("notes"))
        adjustment_type = st.text_input("Cash/Coin adjustment type")
        adjustment_amount = st.number_input("Cash/Coin adjustment amount", step=0.01, value=0.0)
        adjustment_notes = st.text_input("Adjustment notes")

    if st.button("Add cash/coin adjustment", use_container_width=True):
        append_row("coin_adjustments", {
            "entry_id": next_id("adj"), "date": today_pt(), "timestamp_pt": now_pt().isoformat(),
            "user": current_user(), "adjustment_type": adjustment_type, "amount": round(float(adjustment_amount), 2),
            "notes": adjustment_notes, "status": "Open",
        })
        st.success("Adjustment added")
        st.rerun()

    coin_adj = compute_daily_summary(today_pt())["coin_adjustment_total"]
    expected = round(starting_cash + summary["total_sales"] - summary["change_given"] - summary["purchases"] - summary["refunds"] + coin_adj, 2)
    over_short = round(money_on_hand - expected, 2)
    st.dataframe(pd.DataFrame([{
        "Product Sales": summary["product_sales"],
        "Bathroom Sales": summary["bathroom_sales"],
        "Total Sales": summary["total_sales"],
        "Customer Count": summary["customer_count"],
        "Change Given": summary["change_given"],
        "Purchases": summary["purchases"],
        "Refunds": summary["refunds"],
        "Starting Cash": starting_cash,
        "Money on Hand": money_on_hand,
        "Cash/Coin Adjustment transactions": coin_adj,
        "Expected Money on Hand": expected,
        "Over / Short": over_short,
    }]), use_container_width=True, hide_index=True)

    if st.button("Close Day", use_container_width=True):
        existing = read_csv("day_close")
        existing = existing[existing["date"] != today_pt()]
        existing = pd.concat([existing, pd.DataFrame([{
            "date": today_pt(), "day_of_week": summary["day_of_week"], "closed_timestamp_pt": now_pt().isoformat(),
            "closed_by": current_user(), "product_sales": summary["product_sales"], "products_sold_count": summary["products_sold_count"],
            "bathroom_sales": summary["bathroom_sales"], "total_sales": summary["total_sales"], "customer_count": summary["customer_count"],
            "change_given": summary["change_given"], "purchases": summary["purchases"], "refunds": summary["refunds"],
            "starting_cash": starting_cash, "money_on_hand": money_on_hand, "coin_adjustment_total": coin_adj,
            "expected_money_on_hand": expected, "over_short": over_short, "notes": notes, "status": "Closed",
        }])], ignore_index=True)
        write_csv("day_close", existing)

        cumulative = read_csv("cumulative_activity")
        cumulative = cumulative[cumulative["date"] != today_pt()]
        cumulative = pd.concat([cumulative, pd.DataFrame([{
            "date": today_pt(), "day_of_week": summary["day_of_week"], "product_sales": summary["product_sales"],
            "products_sold_count": summary["products_sold_count"], "bathroom": summary["bathroom"],
            "total_sales": summary["total_sales"], "customer_count": summary["customer_count"], "change_given": summary["change_given"],
        }])], ignore_index=True)
        write_csv("cumulative_activity", cumulative)
        st.success("Day closed")
    return_to_menu()

def admin_page():
    if not admin_only():
        st.warning("Admin only.")
        return_to_menu()
        return
    st.subheader("Admin")
    t1, t2, t3, t4, t5 = st.tabs(["Products", "Users", "Inventory Received", "Cumulative Activity", "Reopen Day"])

    with t1:
        products = read_csv("products")
        edited = st.data_editor(products, use_container_width=True, num_rows="dynamic")
        if st.button("Save product master", use_container_width=True):
            write_csv("products", edited)
            st.success("Products updated")

    with t2:
        users = read_csv("users")
        edited_users = st.data_editor(users, use_container_width=True, num_rows="dynamic")
        if st.button("Save users table", use_container_width=True):
            write_csv("users", edited_users)
            st.success("Users updated")
        u = st.text_input("Username for password update")
        pw = st.text_input("New password", type="password")
        if st.button("Set password", use_container_width=True):
            users = read_csv("users")
            mask = users["username"] == u
            if mask.any():
                users.loc[mask, "password_hash"] = hash_pw(pw)
                write_csv("users", users)
                st.success("Password updated")
            else:
                st.error("User not found")

    with t3:
        products = read_csv("products")
        products = products[products["active"] == True]
        inv_map = {}
        for _, row in products.iterrows():
            pname = row["product_name"]
            inv_map[pname] = st.number_input(f"{pname} (cases)", min_value=0, step=1, value=0, key=f"inv_{pname}")
        if st.button("Save inventory received", use_container_width=True):
            for _, row in products.iterrows():
                pname = row["product_name"]
                cases = int(inv_map[pname])
                if cases > 0:
                    append_row("inventory_received", {
                        "entry_id": next_id("inv"), "date": today_pt(), "timestamp_pt": now_pt().isoformat(),
                        "user": current_user(), "product_name": pname, "cases_received": cases,
                        "units_per_case": int(row["units_per_case"]), "units_added": int(cases) * int(row["units_per_case"]),
                        "status": "Open",
                    })
            st.success("Inventory received saved")

    with t4:
        cumulative = read_csv("cumulative_activity")
        st.dataframe(cumulative, use_container_width=True, hide_index=True)
        xls = io.BytesIO()
        with pd.ExcelWriter(xls, engine="openpyxl") as writer:
            cumulative.to_excel(writer, index=False, sheet_name="Cumulative Activity")
        st.download_button(
            "Export Cumulative Activity to Excel",
            xls.getvalue(),
            file_name="cumulative_activity.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

    with t5:
        close_df = read_csv("day_close")
        closed_dates = sorted(close_df.loc[close_df["status"] == "Closed", "date"].astype(str).unique().tolist(), reverse=True) if not close_df.empty else []
        if not closed_dates:
            st.info("No closed days available.")
        else:
            selected_date = st.selectbox("Select date to reopen", closed_dates)
            if st.button("Reopen selected day", use_container_width=True):
                dc = read_csv("day_close")
                dc = dc[dc["date"] != selected_date]
                write_csv("day_close", dc)
                cum = read_csv("cumulative_activity")
                cum = cum[cum["date"] != selected_date]
                write_csv("cumulative_activity", cum)
                st.success(f"Reopened {selected_date}. Cumulative activity removed and will repopulate when closed again.")
    return_to_menu()

def reports_page():
    st.subheader("Reports")
    st.info("Starter reports page included.")
    return_to_menu()

def run_app():
    st.set_page_config(page_title="EZ Coin Laundry App", layout="wide")
    seed_data()
    st.session_state.setdefault("language", "English")
    st.session_state.setdefault("page", "login")
    header()
    flash()
    if not st.session_state.get("authenticated"):
        login_page()
        return
    page = st.session_state.get("page", "menu")
    if page == "menu":
        main_menu()
    elif page == "sales":
        sales_page()
    elif page == "sale_summary":
        sale_summary_page()
    elif page == "customer":
        customer_page()
    elif page == "bathroom":
        bathroom_page()
    elif page == "change":
        change_page()
    elif page == "purchases_refunds":
        purchases_refunds_page()
    elif page == "daily_overview":
        daily_overview_page()
    elif page == "close_day":
        close_day_page()
    elif page == "admin":
        admin_page()
    elif page == "reports":
        reports_page()
    else:
        main_menu()

if __name__ == "__main__":
    run_app()
