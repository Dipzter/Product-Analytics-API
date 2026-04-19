from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

# load dataset
df = pd.read_csv("amazon_ecommerce.csv", low_memory=False)

@app.route("/")
def home():
    return jsonify({
        "message": "Product Analytics API Running",
        "endpoints": {
            "/category-counts": "Number of products per category",
            "/category-prices": "Average price per category",
            "/top-products": "Top 5 products per category based on rating and review count"
        }
    })
    
@app.route("/category-counts")
def category_counts():
    result = (
        df["category"]
        .value_counts()
        .reset_index(name="count")
    )
    result.columns = ["category", "product_count"]
    return jsonify(result.to_dict(orient="records"))

@app.route("/category-prices")
def category_prices():

    result = (
        df.groupby("category")["price"]
        .mean()
        .reset_index()
        .rename(columns={"price": "average_price"})
    )

    result['average_price'] = result['average_price'].round(2)
    
    return jsonify(result.to_dict(orient="records"))

@app.route("/top-products")
def top_products():

    result = (
        df.groupby(["category", "product_id"])
        .agg({
            "rating": "mean",
            "review_count": "sum"
        })
        .reset_index()
        .sort_values(
            ["category", "rating", "review_count"],
            ascending=[True, False, False]
        )
        .groupby("category")
        .head(5)
    )

    result["rating"] = result["rating"].round(2)

    return jsonify(result.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)