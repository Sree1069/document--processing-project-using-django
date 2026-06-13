import os
import zipfile
import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt

from django.shortcuts import render
from django.conf import settings

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans, DBSCAN
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score


def home(request):
    return render(request,"home.html")


def upload(request):
    return render(request, "upload.html")


def run_algorithm(request):

    if request.method == "POST":

        zip_file = request.FILES["zipfile"]
        algorithm = request.POST["algorithm"]

        zip_path = os.path.join(settings.MEDIA_ROOT, zip_file.name)

        with open(zip_path, "wb+") as f:
            for chunk in zip_file.chunks():
                f.write(chunk)

        extract_folder = os.path.join(settings.MEDIA_ROOT, "documents")

        if not os.path.exists(extract_folder):
            os.makedirs(extract_folder)

        # Extract ZIP
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_folder)

        texts = []
        filenames = []
        labels = []
        contents = []

        # READ TEXT FILES
        for root, dirs, files in os.walk(extract_folder):

            for file in files:

                if file.endswith(".txt"):

                    path = os.path.join(root, file)

                    with open(path, "r", encoding="utf-8", errors="ignore") as f:

                        text = f.read().strip()

                        if len(text) > 5:

                            texts.append(text)
                            filenames.append(file)
                            contents.append(text[:200] + "...")

                            labels.append(file.split("1")[0])

        if len(texts) == 0:

            return render(request, "result.html", {
                "error": "No valid text files found."
            })

        # TF-IDF
        vectorizer = TfidfVectorizer(stop_words="english")
        X = vectorizer.fit_transform(texts)

        accuracy = None

        # -----------------------
        # CLUSTERING
        # -----------------------

        if algorithm == "kmeans":

            model = KMeans(n_clusters=3, random_state=0)
            output = model.fit_predict(X)

        elif algorithm == "dbscan":

            model = DBSCAN(eps=0.8, min_samples=2)
            output = model.fit_predict(X)

        # -----------------------
        # CLASSIFICATION
        # -----------------------

        elif algorithm == "svm":

            model = SVC()
            model.fit(X, labels)
            output = model.predict(X)
            accuracy = accuracy_score(labels, output)

        elif algorithm == "dt":

            model = DecisionTreeClassifier()
            model.fit(X, labels)
            output = model.predict(X)
            accuracy = accuracy_score(labels, output)

        elif algorithm == "rf":

            model = RandomForestClassifier()
            model.fit(X, labels)
            output = model.predict(X)
            accuracy = accuracy_score(labels, output)

        else:

            model = MultinomialNB()
            model.fit(X, labels)
            output = model.predict(X)
            accuracy = accuracy_score(labels, output)

        # GRAPH
        plt.figure()

        plt.scatter(range(len(output)), output)

        plt.xlabel("Documents")
        plt.ylabel("Cluster / Prediction")

        graph_path = os.path.join(settings.MEDIA_ROOT, "graph.png")

        plt.savefig(graph_path)
        plt.close()

        return render(request, "result.html", {
            "data": zip(filenames, contents, output),
            "graph": "/media/graph.png",
            "accuracy": accuracy,
            "algorithm": algorithm
        })

    return render(request, "upload.html")