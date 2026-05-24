from flask import Flask, render_template, request, redirect
import pandas as pd

app = Flask(__name__)

# PAGINA PRINCIPAL
@app.route('/')
def inicio():

    productos = pd.read_excel(
        'data/productos.xlsx'
    )

    return render_template(
        'index.html',
        productos=productos.to_dict(
            orient='records'
        )
    )

# VENDER PRODUCTO
@app.route('/vender/<int:id>')
def vender(id):

    productos = pd.read_excel(
        'data/productos.xlsx'
    )

    ventas = pd.read_excel(
        'data/ventas.xlsx'
    )

    fila = productos[
        productos['id'] == id
    ]

    if not fila.empty:

        index = fila.index[0]

        stock = productos.at[index, 'stock']

        if stock > 0:

            productos.at[index, 'stock'] = stock - 1

            nueva_venta = {
                'producto': productos.at[index, 'producto'],
                'cantidad': 1,
                'total': productos.at[index, 'precio']
            }

            ventas.loc[
                len(ventas)
            ] = nueva_venta

            productos.to_excel(
                'data/productos.xlsx',
                index=False
            )

            ventas.to_excel(
                'data/ventas.xlsx',
                index=False
            )

    return redirect('/')

# EJECUTAR
app.run(
    host='0.0.0.0',
    port=5000,
    debug=True
)