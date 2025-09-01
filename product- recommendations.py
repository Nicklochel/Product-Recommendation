Python 3.11.1 (tags/v3.11.1:a7a450f, Dec  6 2022, 19:58:39) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> # product_catalog.py
... 
... # Mock product catalog
... products = [ 
...     {"name": "Eco Water Bottle", "tags": ["eco-friendly", "durable", "recyclable"]}, 
...     {"name": "Trail Backpack", "tags": ["durable", "water-resistant", "lightweight"]}, 
...     {"name": "Vegan Leather Wallet", "tags": ["vegan", "stylish", "compact"]}, 
...     {"name": "Bamboo Toothbrush", "tags": ["eco-friendly", "vegan", "biodegradable"]}, 
...     {"name": "Smartwatch", "tags": ["tech", "durable", "stylish"]}
... ]
... 
... # Collect customer preferences
... customer_preferences = []
... while True:
...     preference = input("Input a preference:\n").strip()
...     if preference:
...         customer_preferences.append(preference)
...     cont = input("Do you want to add another preference? (Y/N): ").strip().upper()
...     if cont == "N":
...         break
... 
... # Convert customer preferences to a set to remove duplicates
... customer_pref_set = set(customer_preferences)
... 
... # Convert product tags to sets
... for product in products:
...     product["tag_set"] = set(product["tags"])
... 
... # Function to count matching tags
... def count_matches(product_tags, customer_pref_set):
...     return len(product_tags & customer_pref_set)  # set intersection
... 
... # Recommendation function
def recommend_products(products, customer_pref_set):
    recommendations = []
    for product in products:
        matches = count_matches(product["tag_set"], customer_pref_set)
        if matches > 0:
            recommendations.append({"name": product["name"], "matches": matches})
    # Sort recommendations by number of matches, descending
    recommendations.sort(key=lambda x: x["matches"], reverse=True)
    return recommendations

# Print recommended products
recommended = recommend_products(products, customer_pref_set)
print("\nRecommended Products:")
for rec in recommended:
    print(f"- {rec['name']} ({rec['matches']} match(es))")

"""
Design Memo:

For this recommendation tool, the core operations used were loops and set intersections. Loops allow us to iterate over the product catalog and the user preferences efficiently. Converting both the customer's preferences and product tags to sets enables us to use set intersection to quickly count the number of matching tags between a product and the customer's preferences. This simplifies comparison and improves readability.

If the product catalog grew to 1,000+ items, performance might become a concern. One potential improvement would be to pre-index products by tags, creating a dictionary where each tag maps to a list of products containing that tag. This would reduce the number of comparisons by only evaluating relevant products. Additionally, more advanced recommendation algorithms could be implemented, such as weighting matches by tag importance, using similarity scores, or integrating machine learning for personalized suggestions.

Overall, this design balances simplicity with efficiency for small catalogs, while providing a clear foundation to scale and improve as the dataset grows.
"""
