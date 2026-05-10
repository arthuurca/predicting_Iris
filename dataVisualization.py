from utils import *
from summarizeDataset import *

#box plot
dataset.plot(kind= 'box', subplots=True, layout= (2,2), sharex=False, sharey=False)
plt.show()

#histogram
dataset.hist()
plt.show()

scatter_matrix(dataset)
plt.show()