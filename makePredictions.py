from utils import *

url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/iris.csv"
names = ['sepal-length', 'sepal-width', 'petal-length', 'petal-width', 'class']
dataset = read_csv(url, names=names)

array = dataset.values

X = array[:, 0:4]
Y = array[:, 4] 

X_train, X_validation, Y_train, Y_validation = train_test_split(X, Y, test_size= 0.20, random_state=1) 

model = SVC(gamma='auto')
model.fit(X_train, Y_train)
predictions = model.predict(X_validation)

print(f"{accuracy_score(Y_validation, predictions)}")
print(f"{confusion_matrix(Y_validation, predictions)}")
print(f"{classification_report(Y_validation, predictions)}")