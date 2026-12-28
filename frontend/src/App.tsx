import "./App.css"
import { useEffect, useState } from "react"
import ProductCard from "./ProductCard"
import { listProducts, type Product } from "./api"

type EstadoCatalogo =
  | { fase: "cargando" }
  | { fase: "error"; mensaje: string }
  | { fase: "listo"; datos: Product[] }

function App() {
  const [unidades, setUnidades] = useState(0)
  const [carga, setCarga] = useState<EstadoCatalogo>({ fase: "cargando" })

  useEffect(() => {
    listProducts()
      .then((lista) => setCarga({ fase: "listo", datos: lista }))
      .catch(() => setCarga({ fase: "error", mensaje: "No pudimos cargar los productos" }))
  }, [])

  function agregar() {
    setUnidades((prev) => prev + 1)
  }

  function quitar() {
    setUnidades((prev) => Math.max(0, prev - 1))
  }

  return (
    <div>
      <p>Productos en el carrito: {unidades}</p>
      <button type="button" onClick={agregar}>Agregar</button>
      <button type="button" onClick={quitar}>Quitar</button>

      {carga.fase === "cargando" && <p>Cargando productos...</p>}
      {carga.fase === "error" && <p>{carga.mensaje}</p>}
      {carga.fase === "listo" && (
        <div className="catalogo">
          {carga.datos.map((articulo) => (
            <ProductCard
            key={articulo.id}
            name={articulo.name}
            price_cents={articulo.price_cents}
            stock={articulo.stock}
            image_url={articulo.image_url}
          />
        ))}
        </div>
      )}
    </div>
  )
}

export default App