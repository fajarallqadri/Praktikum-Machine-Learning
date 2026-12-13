from flask import Flask, render_template, request
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

app = Flask(__name__)

# 1. Load dataset
df = pd.read_csv("data/iris.csv")
FITUR = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
X, y = df[FITUR], df["species"]

# 2. Split data 80% latih : 20% uji
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Latih model KNN (K=5)
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)

# 4. Evaluasi
y_pred = model.predict(X_test)
AKURASI = round(accuracy_score(y_test, y_pred) * 100, 2)
KELAS = list(model.classes_)
CM = confusion_matrix(y_test, y_pred, labels=KELAS).tolist()


@app.route("/", methods=["GET", "POST"])
def index():
    hasil, nilai, error = None, {f: "" for f in FITUR}, None
    if request.method == "POST":
        try:
            nilai = {f: request.form[f] for f in FITUR}
            data = pd.DataFrame([[float(nilai[f]) for f in FITUR]], columns=FITUR)
            hasil = model.predict(data)[0]
        except (ValueError, KeyError):
            error = "Input harus berupa angka."
    return render_template(
        "index.html",
        fitur=FITUR, nilai=nilai, hasil=hasil, error=error,
        akurasi=AKURASI, kelas=KELAS, cm=CM,
        total=len(df), n_train=len(X_train), n_test=len(X_test),
        preview=df.head(10).values.tolist(), kolom=list(df.columns),
        distribusi=df["species"].value_counts().to_dict(),
    )


if __name__ == "__main__":
    app.run(debug=False)
