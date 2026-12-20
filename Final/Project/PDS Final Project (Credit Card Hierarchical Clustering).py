import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay
)

# dataset loading


df = pd.read_csv("CC GENERAL.csv")

print("\nDATASET LOADED SUCCESSFULLY")

print("\nFirst Five Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)


# data validation

print("\nDATA VALIDATION ")

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())

print("\nColumn Names:")
print(df.columns.tolist())


# data cleaning

print("\nDATA CLEANING")


df = df.drop_duplicates()


df = df.drop(columns=["CUST_ID"], errors="ignore")


for column in df.columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )


df = df.replace([np.inf, -np.inf], np.nan)


df = df.dropna(subset=["BALANCE"])


df = df.dropna(how="all")

print("\nData Cleaning Completed")

print("\nUpdated Dataset Shape:")
print(df.shape)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


# data preprocessing

print("\nDATA PREPROCESSING ")


balance_median = df["BALANCE"].median()

df["BALANCE_CATEGORY"] = np.where(
    df["BALANCE"] > balance_median,
    "High Balance",
    "Low Balance"
)

print("\nBalance Median:")
print(balance_median)

print("\nCustomer Balance Categories:")
print(df["BALANCE_CATEGORY"].value_counts())



X = df.drop(
    columns=["BALANCE", "BALANCE_CATEGORY"]
)

y = df["BALANCE_CATEGORY"]


X = X.select_dtypes(include=[np.number])

print("\nFeatures Shape:")
print(X.shape)

print("\nTarget Shape:")
print(y.shape)

print("\nData Preprocessing Completed")


# eda

print("\nEXPLORATORY DATA ANALYSIS ")

print("\nDataset Overview:")
print(df.head())

print("\nCustomer Category Distribution:")
print(y.value_counts())

print("\nFeature Statistics:")
print(X.describe())

print("\nFeature Correlation:")
print(X.corr())


# data visualization

plt.figure(figsize=(7, 5))

y.value_counts().plot(
    kind="bar",
    color=["skyblue", "orange"]
)

plt.title("Customer Balance Category Distribution")
plt.xlabel("Customer Category")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()



plt.figure(figsize=(8, 5))

df["BALANCE"].hist(
    bins=30,
    edgecolor="black"
)

plt.title("Credit Card Balance Distribution")
plt.xlabel("Balance")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


# Correlation Heatmap

plt.figure(figsize=(12, 9))

correlation = X.corr()

plt.imshow(
    correlation,
    cmap="coolwarm",
    aspect="auto",
    vmin=-1,
    vmax=1
)

plt.colorbar(label="Correlation")

plt.xticks(
    range(len(correlation.columns)),
    correlation.columns,
    rotation=90
)

plt.yticks(
    range(len(correlation.columns)),
    correlation.columns
)

plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.show()

# feature selection

print("\nFEATURE SELECTION")

number_of_features = min(10, X.shape[1])

print("\nAvailable Features:")
print(X.shape[1])

print("\nSelected Features:")
print(number_of_features)

print("\nSelectKBest with ANOVA F-test will select the")
print("most relevant features using training data.")


# training and testing split

print("\nTRAINING AND TESTING SPLIT ")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Data Shape:")
print(X_train.shape)

print("\nTesting Data Shape:")
print(X_test.shape)

print("\nTraining Target Distribution:")
print(y_train.value_counts())

print("\nTesting Target Distribution:")
print(y_test.value_counts())


# feature scaling and encoding

print("\n FEATURE SCALING AND ENCODING")

print("\nNumerical Features:")
print(X.select_dtypes(include=np.number).columns.tolist())

print("\nStandardScaler will standardize numerical features.")

print("Target labels are categorical and will be")
print("handled directly by KNeighborsClassifier.")

print("OneHotEncoder is not required because all input")
print("features are numerical.")

# knn

print("\nKNN IMPLEMENTATION")

knn = KNeighborsClassifier(
    n_neighbors=5,
    metric="euclidean"
)

print("\nAlgorithm: K-Nearest Neighbors")

print("Number of Neighbors (K): 5")

print("Distance Metric: Euclidean")




print("\nMODEL TRAINING")



model = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="median")
    ),

    (
        "scaler",
        StandardScaler()
    ),

    (
        "feature_selection",
        SelectKBest(
            score_func=f_classif,
            k=number_of_features
        )
    ),

    (
        "knn",
        knn
    )
])



model.fit(X_train, y_train)

print("\nKNN Model Training Completed Successfully!")




selected_mask = (
    model.named_steps["feature_selection"]
    .get_support()
)

selected_features = X.columns[selected_mask]

print("\nSelected Features:")
print(selected_features.tolist())



print("\nMODEL PREDICTION")


y_pred = model.predict(X_test)

print("\nActual Values:")
print(y_test.head(10).tolist())

print("\nPredicted Values:")
print(y_pred[:10].tolist())



print("\nMODEL EVALUATION")

accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(
    y_test,
    y_pred,
    pos_label="High Balance",
    zero_division=0
)

recall = recall_score(
    y_test,
    y_pred,
    pos_label="High Balance",
    zero_division=0
)

f1 = f1_score(
    y_test,
    y_pred,
    pos_label="High Balance",
    zero_division=0
)

print("\nAccuracy:")
print(round(accuracy * 100, 2), "%")

print("\nPrecision:")
print(round(precision * 100, 2), "%")

print("\nRecall:")
print(round(recall * 100, 2), "%")

print("\nF1 Score:")
print(round(f1 * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


print("\nCONFUSION MATRIX")

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=["Low Balance", "High Balance"]
)

print("\nConfusion Matrix:")
print(cm)



display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Low Balance", "High Balance"]
)

display.plot(
    cmap="Blues",
    values_format="d"
)

plt.title("KNN Confusion Matrix")
plt.tight_layout()
plt.show()


comparison = pd.DataFrame({
    "Actual": y_test.values[:20],
    "Predicted": y_pred[:20]
})

print("\nActual vs Predicted:")
print(comparison)


comparison_counts = pd.crosstab(
    comparison["Actual"],
    comparison["Predicted"]
)

comparison_counts.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Actual vs Predicted Customer Categories")
plt.xlabel("Actual Category")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# results

print("\nRESULTS INTERPRETATION")

print("\nKNN Model Results:")

print("Accuracy:", round(accuracy * 100, 2), "%")

print("Precision:", round(precision * 100, 2), "%")

print("Recall:", round(recall * 100, 2), "%")

print("F1 Score:", round(f1 * 100, 2), "%")


if accuracy >= 0.80:

    print("\nThe model achieved strong accuracy.")

elif accuracy >= 0.60:

    print("\nThe model achieved moderate accuracy.")

else:

    print("\nThe model achieved relatively low accuracy.")


print("\nInterpretation:")

print(
    "Accuracy measures the overall percentage of "
    "correct predictions."
)

print(
    "Precision measures how many predicted High Balance "
    "customers were actually High Balance."
)

print(
    "Recall measures how many actual High Balance "
    "customers were correctly identified."
)

print(
    "F1 Score balances Precision and Recall."
)


print("\nFinal Conclusion:")

print(
    "The KNN classification model was trained and "
    "evaluated using the Credit Card Customer Dataset."
)

print(
    "Customers were classified into High Balance "
    "and Low Balance categories."
)

