import React, { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import api, { endpoints } from '../api/client';
import type { Product } from '../types';
import ProductCard from '../components/ProductCard';
import { Upload, Camera, X } from 'lucide-react';

const VisualSearch = () => {
  const [selectedImage, setSelectedImage] = useState<File | null>(null);
  const [previewUrl, setPreviewUrl] = useState<string | null>(null);

  const mutation = useMutation({
    mutationFn: async (file: File) => {
      const formData = new FormData();
      formData.append('image_file', file);
      const res = await api.post(endpoints.search.image, formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });
      return res.data;
    },
  });

  const handleImageChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      setSelectedImage(file);
      setPreviewUrl(URL.createObjectURL(file));
      mutation.mutate(file);
    }
  };

  const clearSearch = () => {
    setSelectedImage(null);
    setPreviewUrl(null);
    mutation.reset();
  };

  return (
    <div className="max-w-4xl mx-auto">
      <div className="text-center mb-12">
        <h1 className="text-3xl font-bold mb-4">Visual Search</h1>
        <p className="text-gray-600">Upload a photo to find similar products in our catalog.</p>
      </div>

      <div className="bg-white p-8 rounded-2xl shadow-sm border mb-12">
        {!previewUrl ? (
          <label className="flex flex-col items-center justify-center border-2 border-dashed border-gray-300 rounded-xl p-12 cursor-pointer hover:border-indigo-600 hover:bg-indigo-50 transition-all group">
            <div className="bg-indigo-100 p-4 rounded-full text-indigo-600 mb-4 group-hover:scale-110 transition-transform">
              <Upload size={32} />
            </div>
            <span className="text-lg font-semibold mb-1">Click to upload or drag and drop</span>
            <span className="text-sm text-gray-500">PNG, JPG or WEBP (max 5MB)</span>
            <input type="file" className="hidden" accept="image/*" onChange={handleImageChange} />
          </label>
        ) : (
          <div className="relative">
            <img src={previewUrl} alt="Preview" className="w-full max-h-96 object-contain rounded-xl" />
            <button 
              onClick={clearSearch}
              className="absolute top-4 right-4 bg-white p-2 rounded-full shadow-md text-gray-600 hover:text-red-600 transition-colors"
            >
              <X size={20} />
            </button>
            {mutation.isPending && (
              <div className="absolute inset-0 bg-white/80 flex items-center justify-center rounded-xl">
                <div className="flex flex-col items-center gap-4">
                  <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
                  <span className="font-semibold text-indigo-600">Analyzing image...</span>
                </div>
              </div>
            )}
          </div>
        )}
      </div>

      {mutation.isError && (
        <div className="bg-red-50 text-red-600 p-4 rounded-xl mb-8 border border-red-100">
          Failed to analyze image. Please make sure the backend server is running.
        </div>
      )}

      {mutation.data && (
        <div className="space-y-12">
          {mutation.data.best_match && (
            <section>
              <h2 className="text-xl font-bold mb-6 flex items-center gap-2">
                <span className="bg-green-100 text-green-700 px-3 py-1 rounded-full text-sm">Best Match</span>
              </h2>
              <div className="max-w-sm">
                <ProductCard product={mutation.data.best_match} />
              </div>
            </section>
          )}

          <section>
            <h2 className="text-xl font-bold mb-6">Similar Products</h2>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
              {mutation.data.similar_products?.map((product: Product) => (
                <ProductCard key={product.id} product={product} />
              ))}
            </div>
            {(!mutation.data.similar_products || mutation.data.similar_products.length === 0) && (
              <p className="text-gray-500 italic text-center py-8">No similar products found.</p>
            )}
          </section>
        </div>
      )}
    </div>
  );
};

export default VisualSearch;
