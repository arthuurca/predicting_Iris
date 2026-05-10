from utils import read_csv

#lets load the dataset 
url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/iris.csv"
names = ['sepal-length', 'sepal-width', 'petal-length', 'petal-width', 'class'] #csv columns
dataset = read_csv(url, names=names)

print(dataset.shape, "\n")
print(dataset.head(20), "\n")
print(dataset.describe(),"\n")
print(dataset.groupby('class').size(),"\n")