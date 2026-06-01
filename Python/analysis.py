import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Dataset/Superstore.csv", encoding="latin1")

print(df.head())

print(df.columns)

print(df.info())

print(df.describe())

print(df.isnull().sum())

# Fixed Dates columns

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

print(df[['Order Date', 'Ship Date']].dtypes)


# Remove Duplicates Rows

print("Duplicates before:", df.duplicated().sum())
df = df.drop_duplicates()
print("Duplicates after:", df.duplicated().sum())


# Create new date-related columns 

df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Month_Name'] = df['Order Date'].dt.strftime('%b')

print("New columns added successfully")
df[['Order Date', 'Year', 'Month', 'Month_Name']].head()


# Save cleaned dataset into a new CSV file

df.to_csv("Cleaned_Data/superstore_clean.csv", index=False)

print("Clean data saved successfully")



# Analyze which states generate the highest revenue

top_states = df.groupby("State")["Sales"].sum().sort_values(ascending=False)

print(top_states.head(10))



# Analyze which product categories generate the highest profit

top_category_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)

print(top_category_profit)



# Identify products causing the highest business losses

loss_products = df.groupby("Product Name")["Profit"].sum().sort_values()

print(loss_products.head(10))



# Analyze Total Sales by Year

yearly_sales = df.groupby('Year')['Sales'].sum().reset_index()

# groupby('Year') -> Group data based on year
# ['Sales'].sum() -> Calculate total sales for each year
# reset_index() -> Convert grouped result into a clean dataframe


# Create yearly sales trend chart

plt.figure(figsize=(8, 4))

plt.plot(
    yearly_sales['Year'],
    yearly_sales['Sales'],
    marker='o',
    color='blue'
)

# Add chart title and labels

plt.title('Total Sales by Year')

plt.xlabel('Year')

plt.ylabel('Sales ($)')

plt.tight_layout()     # Adjust layout for better visualization

plt.show()              # Display chart



# Analyze top 5 states with highest sales

top_states = df.groupby('State')['Sales'].sum().sort_values(ascending=False).head(5)

# groupby('State') -> Group data by state
# .sum() -> Calculate total sales for each state
# sort_values(ascending=False) -> Sort states from highest to lowest sales
# .head(5) -> Select top 5 states


# Create bar chart for top performing states

plt.figure(figsize=(8, 4))

top_states.plot(kind='bar', color='orange')


# Add chart title and labels

plt.title('Top 5 States by Sales')

plt.xlabel('State')

plt.ylabel('Sales ($)')


# Rotate labels for better readability

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()              # Display chart



# Analyze sales distribution across product categories

category_sales = df.groupby('Category')['Sales'].sum()

# Group data by category and calculate total sales


# Create pie chart for category-wise sales contribution

plt.figure(figsize=(6, 6))

plt.pie(
    category_sales,
    labels=category_sales.index,
    autopct='%1.1f%%',
    colors=['#ff9999', '#66b3ff', '#99ff99']
)

# labels -> Display category names
# autopct -> Show percentage contribution
# colors -> Set custom colors for slices


# Add chart title

plt.title('Sales Distribution by Category')

plt.show()       # Display chart



# Analyze monthly sales trends across different years

monthly_sales = df.groupby(['Year', 'Month'])['Sales'].sum().reset_index()

# Group data by Year and Month
# Calculate total sales for each month


# Create line chart for yearly monthly sales trends

plt.figure(figsize=(12, 4))


# Plot separate sales trend line for each year

for year in monthly_sales['Year'].unique():

    data = monthly_sales[monthly_sales['Year'] == year]

    plt.plot(
        data['Month'],
        data['Sales'],
        marker='o',
        label=str(year)
    )

# Add chart title and axis labels

plt.title('Monthly Sales Trend by Year')

plt.xlabel('Month')

plt.ylabel('Sales ($)')

plt.legend()                 # Display legend for different years

plt.xticks(range(1, 13))     # Show all months from 1 to 12 on x-axis

plt.tight_layout()

plt.show()



# Analyze relationship between sales and profit across categories

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x='Sales',
    y='Profit',
    hue='Category',          #  Different colors for each category
    alpha=0.6                # Add transparency for overlapping points
)

# Add chart title and labels

plt.title('Profit vs Sales by Category')

plt.xlabel('Sales ($)')

plt.ylabel('Profit ($)')

plt.tight_layout()

plt.show()



from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import numpy as np

# Prepare monthly sales data for machine learning forecasting

monthly = df.groupby(['Year', 'Month'])['Sales'].sum().reset_index()

# Group data by Year and Month
# Calculate total sales for each month


# Create time index for ML model training

monthly['Time_Index'] = range(len(monthly))     # Time_Index creates sequential numeric values (0,1,2,3...)


print(monthly.head(10))                         # Display first 10 rows for verification




# Define input feature and target variable

X = monthly[['Time_Index']]         # Input feature

y = monthly['Sales']                # target variable


# Split dataset into training and testing sets

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,random_state=42)

# test_size=0.2 -> Use 20% data for testing
# random_state=42 -> Ensure reproducible results


# Display dataset split information

print("Training rows:", len(X_train))

print("Testing rows:", len(X_test))



# Create Linear Regression model

model = LinearRegression()

# Initialize blank regression model


# Train model using training data

model.fit(X_train, y_train)

# fit() trains the model
# Model learns sales growth patterns from historical data


print("Model trained successfully ")            # Display training confirmation

print("Slope:", round(model.coef_[0], 2))       # Display model slope value

# coef_ represents model slope
# Indicates average monthly sales growth trend



# Predict sales values using testing data

y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)      # MAE measures average prediction error

r2 = r2_score(y_test, y_pred)                  # R2 Score measures model accuracy


# Display evaluation metrics

print(f"Mean Absolute Error: ${round(mae, 2)}")

print(f"R2 Score: {round(r2, 3)}")


# Get last available time index

last_index = monthly['Time_Index'].max()


# Create future time index values for next 6 months

future_months = pd.DataFrame({
    'Time_Index': range(last_index + 1, last_index + 7)
})

# Predict future sales values

future_sales = model.predict(future_months)


# Store predictions in dataframe

future_months['Predicted_Sales'] = future_sales.round(2)


print("📈 Next 6 Months Sales Forecast:")

print(future_months[['Time_Index', 'Predicted_Sales']])




# Create sales forecasting visualization

plt.figure(figsize=(12, 5))


# Plot historical sales data

plt.plot(
    monthly['Time_Index'],
    monthly['Sales'],
    label='Actual Sales',
    color='blue',
    marker='o'
)

# Blue line represents actual historical sales


# Plot future forecasted sales

plt.plot(
    future_months['Time_Index'],
    future_months['Predicted_Sales'],
    label='Forecasted Sales',
    color='red',
    linestyle='--',
    marker='s'
)

# Red dashed line represents predicted future sales


# Add separator between actual and forecasted data

plt.axvline(
    x=last_index,
    color='gray',
    linestyle=':',
    linewidth=2
)


# Add chart title and labels

plt.title('Sales Forecast — Next 6 Months')

plt.xlabel('Month Index')

plt.ylabel('Sales ($)')

plt.legend()

plt.tight_layout()

plt.show()




# -------------------------------
# RANDOM FOREST MODEL
# -------------------------------

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Create Random Forest model

rf_model = RandomForestRegressor(
    n_estimators=100,              # n_estimators -> Number of decision trees
    random_state=42                # Random Forest combines multiple trees for better predictions
)


# Train model using training data

rf_model.fit(X_train, y_train)

print("Random Forest Model Trained Successfully")


# Predict sales values using testing data

rf_pred = rf_model.predict(X_test)


# Calculate evaluation metrics

rf_mae = mean_absolute_error(y_test, rf_pred)

rf_r2 = r2_score(y_test, rf_pred)

print(f"Random Forest MAE: ${round(rf_mae, 2)}")

print(f"Random Forest R2 Score: {round(rf_r2, 3)}")