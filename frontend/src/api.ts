const API_URL = import.meta.env.VITE_API_URL

export type Product = {
  id: number
  name: string
  category: string
  price_cents: number
  stock: number
}

export function listProducts(): Promise<Product[]> {
  return fetch(`${API_URL}/products`).then((respuesta) => {
    if (!respuesta.ok) {
      throw new Error("La API respondió con un error")
    }
    return respuesta.json()
  })
}