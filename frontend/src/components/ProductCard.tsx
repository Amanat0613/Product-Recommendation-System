import React from 'react';
import { Link } from 'react-router-dom';
import type { Product } from '../types';
import { Star } from 'lucide-react';
import api, { endpoints } from '../api/client';

interface ProductCardProps {
  product: Product;
}

const ProductCard: React.FC<ProductCardProps> = ({ product }) => {
  const handleClick = () => {
    // Log click event
    api.post(endpoints.events.log, {
      user_id: 1, // demo
      product_id: product.id,
      event_type: 'click'
    });
  };

  return (
    <Link 
      to={`/product/${product.id}`} 
      onClick={handleClick}
      className="bg-white rounded-xl shadow-sm hover:shadow-md transition-shadow overflow-hidden flex flex-col group"
    >
      <div className="aspect-square bg-gray-100 relative overflow-hidden">
        {product.image_url ? (
          <img 
            src={product.image_url} 
            alt={product.name}
            className="w-full h-full object-cover group-hover:scale-105 transition-transform"
          />
        ) : (
          <div className="w-full h-full flex items-center justify-center text-gray-400">
            No Image
          </div>
        )}
      </div>
      <div className="p-4 flex flex-col flex-grow">
        <div className="text-xs text-indigo-600 font-semibold mb-1 uppercase tracking-wider">
          {product.category}
        </div>
        <h3 className="font-semibold text-gray-900 mb-1 group-hover:text-indigo-600 transition-colors">
          {product.name}
        </h3>
        <div className="flex items-center gap-1 text-yellow-400 mb-3">
          <Star size={14} fill="currentColor" />
          <span className="text-xs text-gray-500 font-medium">4.5</span>
        </div>
        <div className="mt-auto flex items-center justify-between">
          <span className="text-lg font-bold text-gray-900">${product.price}</span>
          <button className="bg-indigo-50 text-indigo-600 px-3 py-1 rounded-lg text-sm font-semibold hover:bg-indigo-100 transition-colors">
            View Details
          </button>
        </div>
      </div>
    </Link>
  );
};

export default ProductCard;
