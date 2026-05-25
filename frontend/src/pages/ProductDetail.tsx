import React from 'react';
import { useParams } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import api, { endpoints } from '../api/client';
import type { Product } from '../types';
import ProductCard from '../components/ProductCard';
import { ShoppingCart, Heart, Share2, Info } from 'lucide-react';

const ProductDetail = () => {
  const { id } = useParams<{ id: string }>();
  const userId = 1; // demo

  const { data: product, isLoading: productLoading } = useQuery({
    queryKey: ['product', id],
    queryFn: async () => {
      const res = await api.get<Product>(endpoints.products.detail(Number(id)));
      return res.data;
    },
  });

  const { data: similar, isLoading: similarLoading } = useQuery({
    queryKey: ['similar', id],
    queryFn: async () => {
      const res = await api.get<Product[]>(endpoints.recommendations.similar(userId, Number(id)));
      return res.data;
    },
    enabled: !!id,
  });

  if (productLoading) {
    return <div className="animate-pulse h-96 bg-gray-200 rounded-3xl" />;
  }

  if (!product) return <div>Product not found</div>;

  return (
    <div className="space-y-16">
      <div className="grid grid-cols-1 md:grid-cols-2 gap-12">
        <div className="aspect-square bg-gray-100 rounded-3xl overflow-hidden shadow-sm">
          {product.image_url ? (
            <img src={product.image_url} alt={product.name} className="w-full h-full object-cover" />
          ) : (
            <div className="w-full h-full flex items-center justify-center text-gray-400">No Image</div>
          )}
        </div>

        <div className="flex flex-col">
          <div className="mb-6">
            <span className="text-indigo-600 font-bold uppercase tracking-widest text-sm">{product.category}</span>
            <h1 className="text-4xl font-extrabold text-gray-900 mt-2">{product.name}</h1>
            <p className="text-gray-500 font-medium text-lg mt-1">{product.brand}</p>
          </div>

          <div className="text-3xl font-bold text-gray-900 mb-8">
            ${product.price}
          </div>

          <div className="bg-gray-50 p-6 rounded-2xl mb-8">
            <h3 className="font-bold flex items-center gap-2 mb-3">
              <Info size={18} className="text-indigo-600" />
              Description
            </h3>
            <p className="text-gray-600 leading-relaxed">
              {product.description || "No description available for this product."}
            </p>
          </div>

          <div className="flex gap-4 mt-auto">
            <button className="flex-grow bg-indigo-600 text-white px-8 py-4 rounded-xl font-bold hover:bg-indigo-700 transition-colors flex items-center justify-center gap-2">
              <ShoppingCart size={20} />
              Add to Cart
            </button>
            <button className="p-4 rounded-xl border-2 border-gray-200 text-gray-400 hover:text-red-500 hover:border-red-200 transition-all">
              <Heart size={24} />
            </button>
            <button className="p-4 rounded-xl border-2 border-gray-200 text-gray-400 hover:text-indigo-600 hover:border-indigo-200 transition-all">
              <Share2 size={24} />
            </button>
          </div>
        </div>
      </div>

      <section>
        <div className="flex items-center justify-between mb-8">
          <h2 className="text-2xl font-bold">Similar Products</h2>
          <span className="text-indigo-600 font-semibold cursor-pointer hover:underline">View all</span>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {similar?.map((p) => (
            <ProductCard key={p.id} product={p} />
          ))}
          {similarLoading && Array(4).fill(0).map((_, i) => (
            <div key={i} className="animate-pulse bg-gray-100 rounded-xl aspect-[3/4]" />
          ))}
        </div>
      </section>
    </div>
  );
};

export default ProductDetail;
