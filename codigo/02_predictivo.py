import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

datos = pd.read_csv("./datos/clientes.csv")
X = datos[["meses_antiguedad", "compras_ano", "gasto_ano", "visitas_web"]]
y = datos["gasto_proximo_mes"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(len(X_train), len(X_test))

modelo = RandomForestRegressor(n_estimators=300, random_state=42)
modelo.fit(X_train, y_train)
print("Modelo entrenado con éxito.")

prediccion = modelo.predict(X_test)
print("Error medio absoluto: ", round(mean_absolute_error(y_test, prediccion), 2), "euros.")

resultado = datos.loc[X_test.index, ["cliente"]].copy()
resultado["gasto_real"] = y_test.values
resultado["gasto_previsto"] = prediccion.round(2)
print(resultado.sort_values("gasto_previsto", ascending=False).head(10))
