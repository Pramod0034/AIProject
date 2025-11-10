import numpy as np # type: ignore
import pandas as pd # type: ignore
even_numbers = np.arange(2, 21, 2)
df_even = pd.DataFrame(even_numbers, columns=['Even Numbers'])
print(df_even)

odd_numbers = np.arange(1, 20, 2)
df_odd = pd.DataFrame(odd_numbers, columns=['Odd Numbers'])
print(df_odd)