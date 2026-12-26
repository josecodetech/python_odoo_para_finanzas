import pandas as pd

ventas = pd.read_csv("./datos/ventas.csv", parse_dates=["fecha"])
print(ventas.head(10))

print(ventas.dtypes)
print("Filas: ", len(ventas))
print(ventas.isna().sum())

ventas["importe"] = ventas["unidades"] * ventas["precio"]
ventas["toral_con_iva"] = ventas["importe"] * (1+ ventas["iva"]/100)
print(ventas.head())

# Informe por cliente
por_cliente = (
    ventas.groupby("cliente", as_index=False)
    .agg(ventas=("importe", "sum"), operaciones=("importe","count"))
    .sort_values("ventas", ascending=False)
)
print(por_cliente.tail())

# Informe por mes
por_mes = ventas.set_index("fecha").resample("ME")["importe"].sum()
print(por_mes.head())

# Generamos ficheros de salida
por_cliente.to_csv("informe_por_cliente.csv", index=False)
por_mes.to_csv("informe_por_mes.csv", index=True)