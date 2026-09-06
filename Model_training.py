import pandas as pd 
import numpy as np 
import sklearn
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.neighbors import KNeighborsClassifier 
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier , VotingClassifier, BaggingClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import joblib

data = pd.read_csv("celebrity_data_new.csv")

x = data.drop("celebrity_name", axis=1)
y = data["celebrity_name"]

le = LabelEncoder()


encoded_y = le.fit_transform(y)
x_train,x_test,y_train,y_test = train_test_split(x,encoded_y,test_size=0.2,random_state=42)

def get_label(y_pred):
    return le.inverse_transform(y_pred)

if __name__=="__main__":
    lr = LogisticRegression()
    lr.fit(x_train,y_train)
    lr_pred = lr.predict(x_test)
    print(f"Accuracy of Logistic Regression : {accuracy_score(lr_pred,y_test)}")
    joblib.dump(lr,"first_model.joblib")
    joblib.dump(le,"label_encoder.joblib")
    print("model and label encoder saved successfully")
    # rm = RandomForestClassifier(n_estimators=100 , max_samples=0.75, random_state=42)
    # rm.fit(x_train,y_train)
    # pred = rm.predict(x_test)
    # print("Accuracy Score",accuracy_score(y_test,pred))
    # print("Cross Val Score",np.mean(cross_val_score(LogisticRegression(), x_train,y_train, cv=10, scoring='accuracy')))


# print(le.classes_)
# print(encoded_y[:5])
# scvc = SVC()
# knn = KNeighborsClassifier()
# rm = RandomForestClassifier()
# de = DecisionTreeClassifier()

# scvc.fit(x_train,y_train)
# knn.fit(x_train,y_train)
# rm.fit(x_train,y_train)
# # de.fit(x_train,y_train)
# scvc_pred = scvc.predict(x_test)
# knn_pred = knn.predict(x_test)
# rm_pred = rm.predict(x_test)
# # de_pred =de.predict(x_test)
# print(f"Accuracy Score of KNN : {accuracy_score(knn_pred,y_test)}")
# print(f"Accuracy Score of SVC : {accuracy_score(scvc_pred,y_test)}")
# print(f"Accuracy Score of Random Forest : {accuracy_score(rm_pred,y_test)}")
# # print(f"Accuracy Score of Descion Tree : {accuracy_score(de_pred,y_test)}")


# estimators =[("svc",scvc),("knn",knn),("rm",rm),("lr",lr)]
#estimators =[("knn",knn),("rm",rm),("lr",lr)]
# org = le.inverse_transform(scvc_pred)
# print(org)

# print(type(x_test))
# print(x_test.iloc[0,:])

# for estimator in estimators:
#     x= cross_val_score(estimator[1],x_train,y_train, cv=10, scoring="accuracy")
#     print(estimator[0],np.round(np.mean(x),2))

#VOting Classifier

# voting = BaggingClassifier(estimators=estimators, voting="hard")
# x= cross_val_score(voting, x_train,y_train,cv=10,scoring="accuracy")
# print(np.round(np.mean(x),2))

# bagging = BaggingClassifier(
#     estimator=lr,
#     n_estimators=10,
#     max_samples=0.6,
#     bootstrap=True,
#     random_state=42
# )

# bagging.fit(x_train,y_train)
# y_pred = bagging.predict(x_test)
# print("bagging accuracy score", accuracy_score(y_pred, y_test))
    # params = {
    #     'base_estimator':[None, LogisticRegression(), SVC(), RandomForestClassifier(), KNeighborsClassifier()],
    #     'max_samples':[0.4,0.5,0.6,0.8,1.0],
    #     'max_features':[0.5,0.4,0.6,0.8,1.0],
    #     'bootstrap':[False,True],
    #     'bootstrap_features':[True,False]
    # }
    # baggign_gridsearch = GridSearchCV(BaggingClassifier(random_state=42),param_grid=params, cv=5,n_jobs=1,verbose=1, scoring='accuracy')
    # baggign_gridsearch.fit(x_train,y_train)
    # print(baggign_gridsearch.best_params_)
    # print(baggign_gridsearch.best_score_)
