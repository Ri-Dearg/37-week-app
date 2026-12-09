import pandas as pd
import numpy as np

# Load the real titanic dataset
df = pd.read_csv('titanic.csv')

# 1. Rename columns to be intentionally inconsistent
df = df.rename(
    columns={
        'pclass': 'Passenger Class',
        'sex': 'Sex ',
        'age': 'Age',
        'fare': 'Fare (£)',
        'embarked': 'EMBARKED',
        'survived': 'survived',
    }
)

# 2. Inject some casing and whitespace issues into 'Sex '
np.random.seed(42)
messy_sex = ['MALE', ' Male ', 'female', 'Female ', '  female']
df.loc[0:25, 'Sex '] = np.random.choice(messy_sex, 26)

# 3. Inject invalid negative values for 'Age'
df.loc[10:15, 'Age'] = -14.0
df.loc[880:885, 'Age'] = -5.5

# 4. Inject massive outliers for 'Fare (£)'
df.loc[25, 'Fare (£)'] = 9999.99
df.loc[100, 'Fare (£)'] = 8500.00

# 5. Append exact duplicate rows at the end
df = pd.concat([df, df.tail(5)], ignore_index=True)

# Save to the messy CSV for the students
df.to_csv('titanic_messy.csv', index=False)
print('titanic_messy.csv generated successfully!')
