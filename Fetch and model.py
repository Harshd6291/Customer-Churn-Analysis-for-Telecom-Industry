import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.preprocessing import LabelEncoder
import shap
import matplotlib.pyplot as plt

# CONNECT AND PULL DATA FROM MYSQL
DB_USER= "root"
DB_PASSWORD = "Harsh"  #change it with your password
DB_HOST= "localhost"
DB_PORT=3306
DB_NAME="telecom_churn"
engine = create_engine( f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)
df = pd.read_sql("SELECT * FROM customers", con=engine)
print(f"PUlled{len(df)} roes from MySQL")

# FEATURE PREP
df = df.drop("customerID", axis=1) 
cat_cols = df.select_dtypes(include="object").columns.drop("Churn")
le = LabelEncoder()
for col in cat_cols:
    df[col] = le.fit_transform(df[col])
 
df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})
 
X = df.drop("Churn", axis=1)
y = df["Churn"]

#TRAIN/TEST SPLIT +MODEL
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
 
model = RandomForestClassifier(
    n_estimators=200, random_state=42, class_weight="balanced"
)
model.fit(X_train, y_train)
 
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))
print("ROC-AUC:", roc_auc_score(y_test, model.predict_proba(X_test)[:, 1]))

#CUSTOMER SEGMENTATION
df["churn_probability"] = model.predict_proba(X)[:, 1]
 
def segment(prob):
    if prob > 0.6:
        return "At Risk"
    elif prob > 0.3:
        return "Dormant"
    else:
        return "Loyal"
 
df["segment"] = df["churn_probability"].apply(segment)
print(df["segment"].value_counts())

#EXPROT RESULTS
df.to_csv("churn_predictions_segmented.csv", index=False)
print("Saved churn_predictions_segmented.csv")
 
# Optional: write segmentation results back into MySQL as a new table
df.to_sql("churn_predictions", con=engine, if_exists="replace", index=False)
print("Saved results to MySQL table `churn_predictions`.")