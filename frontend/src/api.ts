const API_URL = import.meta.env.VITE_API_URL

export type Product = {
  id: number
  name: string
  category: string
  price_cents: number
  stock: number
  image_url: string | null
}

export function buildImageUrl(path: string): string {
  return `${API_URL}${path}`
}

export async function listProducts(): Promise<Product[]> {
  const response = await fetch(`${API_URL}/products`)
  if (!response.ok) {
    throw new Error("Failed to fetch products")
  }
  return response.json()
}