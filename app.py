from flask import Flask, render_template, request
from Bio import Entrez

Entrez.email = "varshbhat08@gmail.com"

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    disease = request.form["disease"]

    handle = Entrez.esearch(db="clinvar", term=disease, retmax=5)
    records = Entrez.read(handle, validate=False)
    ids = records["IdList"]

    results = []

    if ids:
        summary_handle = Entrez.esummary(db="clinvar", id=",".join(ids))
        summaries = Entrez.read(summary_handle, validate=False)

        for item in summaries:
            try:
                results.append({
                    "id": str(item.get("uid", "N/A")),
                    "title": str(item.get("title", "No title available"))
                })
            except:
                continue

    return render_template("result.html", results=results, disease=disease)

if __name__ == "__main__":
    app.run(debug=True)