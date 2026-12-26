import { useEffect, useState } from "react"
import ProductCard from "./ProductCard"

type Product = {
  id: number
  name: string
  category: string
  price_cents: number
  stock: number
}

type EstadoCatalogo =
  | { fase: "cargando" }
  | { fase: "error"; mensaje: string }
  | { fase: "listo"; datos: Product[] }

function App() {
  const [unidades, setUnidades] = useState(0)
  const [carga, setCarga] = useState<EstadoCatalogo>({ fase: "cargando" })

  useEffect(() => {
    fetch("http://localhost:8001/products")
      .then((respuesta) => {
        if (!respuesta.ok) {
          throw new Error("La API respondió con un error")
         }
        return respuesta.json()
      })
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
      <p>Unidades en el carrito: {unidades}</p>
      <button type="button" onClick={agregar}>Agregar</button>
      <button type="button" onClick={quitar}>Quitar</button>

      {carga.fase === "cargando" && <p>Cargando productos...</p>}
      {carga.fase === "error" && <p>{carga.mensaje}</p>}
      {carga.fase === "listo" &&
        carga.datos.map((articulo) => (
          <ProductCard
            key={articulo.id}
            name={articulo.name}
            price_cents={articulo.price_cents}
            stock={articulo.stock}
          />
        ))}
    </div>
  )
}

export default App