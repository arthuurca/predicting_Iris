from utils import *

url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/iris.csv"
names = ['sepal-length', 'sepal-width', 'petal-length', 'petal-width', 'class']
dataset = read_csv(url, names=names)

array = dataset.values

X = array[:, 0:4]
Y = array[:, 4] 

X_train, X_validation, Y_train, Y_validation = train_test_split(X, Y, test_size= 0.20, random_state=1) #utiliza 20% para validação por isso testsize= 0.2

#lets select which model is the best for our objective

models = []

models.append(('LR', LogisticRegression(max_iter=1000)))
models.append(('LDA', LinearDiscriminantAnalysis()))
models.append(('KNN', KNeighborsClassifier()))
models.append(('CART', DecisionTreeClassifier()))
models.append(('NB', GaussianNB()))
models.append(('SVM', SVC(gamma='auto')))

results = []
names = []

for name, model in models:
    kfold = StratifiedKFold(n_splits=10, random_state=1, shuffle=True) #train 1 time and test 10 times
    cv_results = cross_val_score(model, X_train, Y_train, cv=kfold, scoring='accuracy')
    results.append(cv_results)
    names.append(name)
    print(f"{name}: {cv_results.mean()} ({cv_results.std()})")

plt.boxplot(results, labels=names)
plt.title('Algorithm comparison')
plt.show()