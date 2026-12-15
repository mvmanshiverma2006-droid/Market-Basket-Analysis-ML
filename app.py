from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)
product_names = sorted(
    pd.read_csv(
        "data/processed/cleaned_retail.csv",
        usecols=["Description"]
    )["Description"].dropna().str.upper().unique()
)



@app.route("/", methods=["GET", "POST"])
def index():

    recommendations = []
    selected_product = ""

    rules = pd.read_csv("outputs/association_rules.csv")

    if request.method == "POST":

        selected_product = request.form.get("product", "").strip().upper()

        recommendations_dict = {}

        for _, row in rules.iterrows():

            antecedents = str(row["antecedents"]).upper()

            if selected_product in antecedents:

                product = str(row["consequents"])

                if product not in recommendations_dict:

                    recommendations_dict[product] = {
                        "product": product,
                        "confidence": round(float(row["confidence"]) * 100, 2),
                        "lift": round(float(row["lift"]), 2)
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
    return app.send_static_file("Market_Basket_Analysis_Report.pdf")


if __name__ == "__main__":
    app.run(debug=True)