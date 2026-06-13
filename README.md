# 📄 Document Processing System using Machine Learning

A web-based application that performs **Document Classification** and **Document Clustering** using Machine Learning algorithms, built with Django.

---

## 🚀 Overview

The **Document Processing System** allows users to upload a dataset of text documents in ZIP format and apply machine learning algorithms to:

* 📊 Classify documents into predefined categories
* 📁 Cluster similar documents without labels

The system processes text data, converts it into numerical features, applies ML algorithms, and presents results with visualization.

---

## ✨ Features

* Upload dataset in `.zip` format
* Automatic extraction of `.txt` files
* Text preprocessing using **TF-IDF**
* Multiple ML algorithms support
* Clean and interactive UI
* Displays:

  * Document name
  * Content preview
  * Predicted class / cluster
  * Graph visualization
  * Accuracy (for classification)

---

## 🧠 Algorithms Used

### 🔹 Classification

* Support Vector Machine (SVM)
* Decision Tree
* Random Forest
* Naive Bayes

### 🔹 Clustering

* K-Means
* DBSCAN

---

## 🛠️ Tech Stack

| Category         | Technology     |
| ---------------- | -------------- |
| Backend          | Python, Django |
| Machine Learning | Scikit-learn   |
| Visualization    | Matplotlib     |
| Frontend         | HTML, CSS      |

---

## 📂 Project Structure

```
mlproject/
│
├── mlapp/
│   ├── views.py
│   ├── templates/
│   │   ├── home.html
│   │   ├── upload.html
│   │   ├── result.html
│
├── media/
│   ├── documents/
│   ├── graph.png
│
├── mlproject/
│   ├── settings.py
│   ├── urls.py
│
└── manage.py
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/document-processing-system.git
cd document-processing-system
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install django scikit-learn matplotlib
```

### 4. Run migrations

```bash
python manage.py migrate
```

### 5. Start server

```bash
python manage.py runserver
```

---

## 🌐 Usage

1. Open the application in browser:

```
http://127.0.0.1:8000/
```

2. Upload a ZIP file containing `.txt` documents
3. Select:

   * Processing Type (Classification / Clustering)
   * Algorithm
4. Click **Run**
5. View results and graph output

---

## 📦 Dataset Format

Your ZIP file should contain `.txt` files.

### Example:

```
sports1.txt
sports2.txt
technology1.txt
politics1.txt
```

### ⚠️ Important

* File naming is used for classification labels
* Format:

```
<label><number>.txt
```

Example:

```
sports1.txt → label = sports
```

---

## 📊 Output

* Document-wise predictions
* Cluster assignments
* Graph visualization
* Accuracy (for classification algorithms)

---

## 🔮 Future Enhancements

* Support for PDF and DOCX files
* Confusion matrix and performance metrics
* Improved UI/UX
* Cloud deployment
* Integration of deep learning models

---

## 📌 Conclusion

This project demonstrates the integration of **Machine Learning with Web Development** to automate document analysis. It provides a scalable solution for organizing and understanding large collections of text data.

---

## 👨‍💻 Author
SREE LATHA

---

## 📜 License

This project is developed for educational purposes.

---
