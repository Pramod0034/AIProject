# Built-in library
import math
import numpy as np # pyright: ignore[reportMissingImports]
import pandas as pd # pyright: ignore[reportMissingModuleSource]

#print(math.sqrt(16))

#Third-party library
#import numpy as np
arr = np.array([1, 2, 3, 4])
print("Mean:", np.mean(arr))

#import pandas as pd
data = {"Name": ["Pramod", "Kumar"], "Age": [25, 30]}
df = pd.DataFrame(data)
print(df)
