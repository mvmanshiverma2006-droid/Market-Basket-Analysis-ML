from flask import Flask, render_template, request
import pandas as pd
from pathlib import Path

app = Flask(__name__)

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Load association rules
RULES_PATH = BASE_DIR / "outputs" / "association_rules.csv"

rules = pd.read_csv(RULES_PATH)


# Convert comma-separated itemsets into individual products
def split_products(value):
    return [
        product.strip().upper()
        for product in str(value).split(",")
        if product.strip()
    ]


# Generate product dropdown list from association rules
all_products = set()

for _, row in rules.iterrows():
    all_products.update(split_products(row["antecedents"]))
    all_products.update(split_products(row["consequents"]))

product_names = sorted(all_products)


@app.route("/", methods=["GET", "POST"])
def index():

    recommendations = []
    selected_product = ""

    if request.method == "POST":

        selected_product = request.form.get(
            "product", ""
        ).strip().upper()

        recommendations_dict = {}

        for _, row in rules.iterrows():

            antecedents = split_products(row["antecedents"])

            if selected_product in antecedents:

                consequents = split_products(row["consequents"])

                for product in consequents:

                    if product == selected_product:
                        continue

                    if product not in recommendations_dict:

                        recommendations_dict[product] = {
                            "product": product,
                            "confidence": round(
                                float(row["confidence"]) * 100, 2
                            ),
                            "lift": round(
                                float(row["lift"]), 2
                            )
                        }

        recommendations = sorted(
            recommendations_dict.values(),
            key=lambda x: (x["confidence"], x["lift"]),
            reverse=True
        )[:10]

    return render_template(
        "index.html",
        recommendations=recommendations,
        selected_product=selected_product,
        product_names=product_names
    )


@app.route("/report")
def report():
    return app.send_static_file(
        "Market_Basket_Analysis_Report.pdf"
    )


if __name__ == "__main__":
    app.run(debug=False)