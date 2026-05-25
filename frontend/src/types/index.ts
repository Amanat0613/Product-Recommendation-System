export interface Product {
  id: number;
  name: string;
  description: string;
  category: string;
  brand: string;
  price: number;
  image_url: string;
  inventory: number;
}

export interface User {
  id: number;
  email: string;
  segment: string;
  created_at: string;
}

export interface Offer {
  id: number;
  type: string;
  discount_pct: number;
  product_id: number;
  expires_at: string;
  claimed: boolean;
}

export interface AlertPreferences {
  back_in_stock: boolean;
  price_drop: boolean;
  new_arrivals: boolean;
  abandoned_cart: boolean;
  flash_sale: boolean;
}
