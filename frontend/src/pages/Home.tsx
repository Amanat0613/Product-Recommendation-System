import React, { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import api, { endpoints } from '../api/client';
import type { Product } from '../types';
import ProductCard from '../components/ProductCard';
import { Search, Sparkles, TrendingUp, Clock, Zap, Camera } from 'lucide-react';
import { Link } from 'react-router-dom';

const Home = () => {
  const userId = 1;
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedCategory, setSelectedCategory] = useState<string | null>(null);

  const { data: recommendations, isLoading: isRecLoading, isError } = useQuery({
    queryKey: ['recommendations', userId],
    queryFn: async () => {
      const res = await api.get<Product[]>(endpoints.recommendations.user(userId));
      return res.data;
    },
  });

  const { data: allProducts, isLoading: isProductsLoading } = useQuery({
    queryKey: ['products'],
    queryFn: async () => {
      const res = await api.get<Product[]>(endpoints.products.list);
      return res.data;
    },
  });

  if (isError) {
    return (
      <div className="bg-red-50 p-8 rounded-2xl text-center max-w-2xl mx-auto mt-12">
        <h2 className="text-red-800 font-bold text-xl mb-2">Backend Connection Error</h2>
        <p className="text-red-600">Make sure your FastAPI server is running at http://localhost:8000</p>
      </div>
    );
  }

  const categories = Array.from(new Set(allProducts?.map(p => p.category) || []));
  
  const filterFn = (p: Product) => {
    const query = searchQuery.toLowerCase();
    const matchesSearch = 
      p.name.toLowerCase().includes(query) || 
      p.category.toLowerCase().includes(query) ||
      (p.brand?.toLowerCase().includes(query)) ||
      (p.description?.toLowerCase().includes(query));
    
    const matchesCategory = selectedCategory ? p.category === selectedCategory : true;
    return matchesSearch && matchesCategory;
  };

  const filteredRecommendations = recommendations?.filter(filterFn) || [];
  const filteredProducts = allProducts?.filter(filterFn) || [];

  const trendingProducts = filteredProducts.slice(0, 4);
  const newArrivals = [...filteredProducts].reverse().slice(0, 4);

  return (
    <div className="space-y-16 pb-20">
      {/* Hero Section */}
      <section className="relative overflow-hidden rounded-3xl bg-indigo-600 text-white p-8 md:p-16 shadow-xl">
        <div className="relative z-10 max-w-2xl">
          <div className="inline-flex items-center gap-2 bg-indigo-500/50 px-4 py-2 rounded-full text-sm font-bold mb-6 border border-white/20">
            <Sparkles size={16} />
            <span>AI-Powered Recommendations</span>
          </div>
          <h1 className="text-4xl md:text-6xl font-black mb-6 leading-tight">
            Discover Products <br />
            <span className="text-indigo-200 text-3xl md:text-5xl">Tailored to Your Style</span>
          </h1>
          <p className="text-indigo-100 text-lg mb-10 max-w-lg">
            Our advanced AI analyzes your preferences to suggest the perfect match. Experience the future of personalized shopping.
          </p>
          
          <div className="relative max-w-md group">
            <Search className="absolute left-4 top-1/2 -translate-y-1/2 text-indigo-300 group-focus-within:text-white transition-colors" />
            <input 
              type="text" 
              placeholder="Search products, brands, styles..." 
              className="w-full bg-white/10 border border-white/20 rounded-2xl py-4 pl-12 pr-4 text-white placeholder:text-indigo-200 focus:outline-none focus:ring-2 focus:ring-white/50 transition-all backdrop-blur-md"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
            />
          </div>
        </div>
        
        {/* Background decorative elements */}
        <div className="absolute top-0 right-0 w-1/2 h-full hidden lg:block">
          <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-96 h-96 bg-indigo-400 rounded-full blur-3xl opacity-30 animate-pulse" />
          <div className="absolute top-1/4 right-1/4 w-64 h-64 bg-purple-400 rounded-full blur-3xl opacity-20" />
        </div>
      </section>

      {/* Visual Search CTA */}
      <section className="bg-white rounded-3xl p-8 border border-indigo-50 flex flex-col md:flex-row items-center justify-between gap-8 shadow-sm">
        <div className="flex items-center gap-6">
          <div className="bg-indigo-100 p-4 rounded-2xl text-indigo-600">
            <Camera size={32} />
          </div>
          <div>
            <h2 className="text-2xl font-bold text-gray-900">Visual Search</h2>
            <p className="text-gray-500">Have a photo? Upload it to find similar products instantly.</p>
          </div>
        </div>
        <Link 
          to="/search" 
          className="bg-indigo-600 text-white px-8 py-4 rounded-xl font-bold hover:bg-indigo-700 transition-all shadow-lg shadow-indigo-200 whitespace-nowrap"
        >
          Try Image Search
        </Link>
      </section>

      {/* Categories Section */}
      <section>
        <div className="flex items-center justify-between mb-8">
          <h2 className="text-2xl font-bold text-gray-900 flex items-center gap-2">
            <Zap className="text-yellow-500" />
            Quick Categories
          </h2>
        </div>
        <div className="flex flex-wrap gap-4">
          <button 
            onClick={() => setSelectedCategory(null)}
            className={`px-6 py-3 rounded-2xl font-semibold transition-all ${
              selectedCategory === null 
                ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-200' 
                : 'bg-white border border-gray-100 text-gray-600 hover:border-indigo-600 hover:text-indigo-600'
            }`}
          >
            All
          </button>
          {categories.map(category => (
            <button 
              key={category} 
              onClick={() => setSelectedCategory(category === selectedCategory ? null : category)}
              className={`px-6 py-3 rounded-2xl font-semibold transition-all ${
                selectedCategory === category 
                  ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-200' 
                  : 'bg-white border border-gray-100 text-gray-600 hover:border-indigo-600 hover:text-indigo-600'
              }`}
            >
              {category}
            </button>
          ))}
          {categories.length === 0 && (
            <div className="text-gray-400 italic">No categories available yet.</div>
          )}
        </div>
      </section>

      {/* Personalized Recommendations */}
      <section>
        <div className="flex items-center justify-between mb-8">
          <h2 className="text-2xl font-bold text-gray-900 flex items-center gap-2">
            <Sparkles className="text-indigo-600" />
            Recommended For You
          </h2>
          <span className="text-indigo-600 font-bold text-sm cursor-pointer hover:underline">Refine Interests</span>
        </div>
        
        {isRecLoading ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
            {[1,2,3,4].map(i => (
              <div key={i} className="animate-pulse bg-gray-100 rounded-2xl aspect-[3/4]" />
            ))}
          </div>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
            {filteredRecommendations.map((product) => (
              <ProductCard key={product.id} product={product} />
            ))}
            {filteredRecommendations.length === 0 && (
              <div className="col-span-full py-12 text-center text-gray-500 italic">
                No recommendations found in this category.
              </div>
            )}
          </div>
        )}
      </section>

      {/* Trending Now */}
      <section>
        <div className="flex items-center justify-between mb-8">
          <h2 className="text-2xl font-bold text-gray-900 flex items-center gap-2">
            <TrendingUp className="text-red-500" />
            Trending Now
          </h2>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {isProductsLoading ? (
            [1,2,3,4].map(i => (
              <div key={i} className="animate-pulse bg-gray-100 rounded-2xl aspect-[3/4]" />
            ))
          ) : (
            trendingProducts.map(product => (
              <ProductCard key={product.id} product={product} />
            ))
          )}
          {!isProductsLoading && trendingProducts.length === 0 && (
            <div className="col-span-full py-12 text-center text-gray-500 italic">
              No trending products found in this category.
            </div>
          )}
        </div>
      </section>

      {/* New Arrivals */}
      <section>
        <div className="flex items-center justify-between mb-8">
          <h2 className="text-2xl font-bold text-gray-900 flex items-center gap-2">
            <Clock className="text-green-500" />
            New Arrivals
          </h2>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {isProductsLoading ? (
            [1,2,3,4].map(i => (
              <div key={i} className="animate-pulse bg-gray-100 rounded-2xl aspect-[3/4]" />
            ))
          ) : (
            newArrivals.map(product => (
              <ProductCard key={product.id} product={product} />
            ))
          )}
          {!isProductsLoading && newArrivals.length === 0 && (
            <div className="col-span-full py-12 text-center text-gray-500 italic">
              No new arrivals found in this category.
            </div>
          )}
        </div>
      </section>
    </div>
  );
};

export default Home;
