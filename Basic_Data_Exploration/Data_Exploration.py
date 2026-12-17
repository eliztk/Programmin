import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor


melbourne_data = pd.read_csv('melb_data.csv')

print(melbourne_data.describe())
print(melbourne_data.columns)

melbourne_data = melbourne_data.dropna(axis=0)
print(melbourne_data)


y = melbourne_data.Price

melbourne_features = ['Rooms', 'Bathroom', 'Landsize', 'Lattitude', 'Longtitude']
X = melbourne_data[melbourne_features]

print(X.describe())
print(X.head())


train_X, val_X, train_y, val_y = train_test_split(
    X, y, random_state=0
)


melbourne_model = DecisionTreeRegressor(random_state=1)
melbourne_model.fit(train_X, train_y)

# predicted_home_prices = melbourne_model.predict(X)
# mae = mean_absolute_error(y, predicted_home_prices)
# print("Mean Absolute Error (In-Sample):", mae)

val_predictions = melbourne_model.predict(val_X)
mae = mean_absolute_error(val_y, val_predictions)

print("Mean Absolute Error (Validation):", mae)


def get_mae(max_leaf_nodes, train_X, val_X, train_y, val_y):
    model = DecisionTreeRegressor(
        max_leaf_nodes=max_leaf_nodes,
        random_state=0
    )
    model.fit(train_X, train_y)
    preds_val = model.predict(val_X)
    mae = mean_absolute_error(val_y, preds_val)
    return mae


for max_leaf_nodes in [5, 50, 500, 5000]:
    my_mae = get_mae(max_leaf_nodes, train_X, val_X, train_y, val_y)
    print(
        "Max leaf nodes: %d  \t\t Mean Absolute Error: %d"
        % (max_leaf_nodes, my_mae)
    )


features_rooms = ['Rooms', 'Bathroom']
X_rooms = melbourne_data[features_rooms]

train_X_rooms, val_X_rooms, train_y_rooms, val_y_rooms = train_test_split(
    X_rooms, y, random_state=0
)

rooms_mae_500 = get_mae(
    500, train_X_rooms, val_X_rooms, train_y_rooms, val_y_rooms
)

print("Mean Absolute Error (Decision Tree, 2 features):", rooms_mae_500)


forest_model = RandomForestRegressor(random_state=1)
forest_model.fit(train_X, train_y)

melb_preds = forest_model.predict(val_X)
forest_mae = mean_absolute_error(val_y, melb_preds)

print("Mean Absolute Error (Random Forest, 5 features):", forest_mae)


rooms_forest_model = RandomForestRegressor(random_state=1)
rooms_forest_model.fit(train_X_rooms, train_y_rooms)

rooms_forest_preds = rooms_forest_model.predict(val_X_rooms)
rooms_forest_mae = mean_absolute_error(val_y_rooms, rooms_forest_preds)

print("Mean Absolute Error (Random Forest, 2 features):", rooms_forest_mae)


print("Making predictions for the following 5 houses:")
print(X.head())

print("The predictions are:")
print(melbourne_model.predict(X.head()))


