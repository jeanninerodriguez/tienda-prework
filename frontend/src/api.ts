const API_URL = import.meta.env.VITE_API_URL

export interface Category {
  id: number;
  name: string;
}

export type Product = {
  id: number
  name: string
  category: Category;
  price_cents: number
  stock: number
  image_url: string | null
  description: string | null;
}

export type ProductPage = {
  items: Product[]
  next_cursor: number | null
}

export function buildImageUrl(path: string): string {
  return `${API_URL}${path}`
}

export async function listProducts(
  categoryId: number | null,
  cursor: number | null,
): Promise<ProductPage> {
  const params = new URLSearchParams()
  if (categoryId !== null) params.set("category_id", String(categoryId))
  if (cursor !== null) params.set("cursor", String(cursor))

  const response = await fetch(`${API_URL}/products?${params}`)
  if (!response.ok) {
    throw new Error("Failed to fetch products")
  }
  return response.json()
}

export async function listCategories(): Promise<Category[]> {
  const response = await fetch(`${API_URL}/categories`)
  if (!response.ok) {
    throw new Error("Failed to fetch categories")
  }
  return response.json()
}