import React from 'react';
import { useQuery } from '@tanstack/react-query';
import api, { endpoints } from '../api/client';
import type { Offer, Product } from '../types';
import { Ticket, Clock, ArrowRight } from 'lucide-react';
import { Link } from 'react-router-dom';

const Offers = () => {
  const userId = 1; // demo

  const { data: offers, isLoading } = useQuery({
    queryKey: ['offers', userId],
    queryFn: async () => {
      const res = await api.get<Offer[]>(endpoints.offers.user(userId));
      return res.data;
    },
  });

  if (isLoading) {
    return <div className="animate-spin h-12 w-12 border-b-2 border-indigo-600 mx-auto mt-20" />;
  }

  return (
    <div className="max-w-5xl mx-auto">
      <div className="mb-12">
        <h1 className="text-3xl font-bold mb-2">Your Exclusive Offers</h1>
        <p className="text-gray-600 text-lg">Personalized deals based on your shopping style.</p>
      </div>

      <div className="grid gap-8">
        {offers?.map((offer) => (
          <div key={offer.id} className="bg-white rounded-3xl overflow-hidden shadow-sm border border-indigo-100 flex flex-col md:flex-row group hover:shadow-lg transition-all duration-300">
            <div className="bg-indigo-600 text-white p-8 md:w-64 flex flex-col items-center justify-center text-center relative overflow-hidden">
              <div className="absolute top-0 right-0 w-32 h-32 bg-white/10 rounded-full -mr-16 -mt-16" />
              <div className="absolute bottom-0 left-0 w-24 h-24 bg-black/10 rounded-full -ml-12 -mb-12" />
              
              <div className="text-5xl font-black mb-1">{offer.discount_pct}%</div>
              <div className="text-sm font-bold uppercase tracking-widest opacity-80">OFF</div>
              <Ticket className="mt-4 opacity-30" size={48} />
            </div>
            
            <div className="p-8 flex-grow flex flex-col">
              <div className="flex justify-between items-start mb-4">
                <div>
                  <h3 className="text-2xl font-bold text-gray-900 group-hover:text-indigo-600 transition-colors">{offer.type}</h3>
                  <div className="flex items-center gap-2 text-gray-500 mt-1">
                    <Clock size={16} />
                    <span className="text-sm">Expires: {new Date(offer.expires_at).toLocaleDateString()}</span>
                  </div>
                </div>
                <span className="bg-indigo-50 text-indigo-700 px-4 py-2 rounded-full text-xs font-bold uppercase tracking-wider">
                  Active
                </span>
              </div>
              
              <p className="text-gray-600 mb-8 max-w-lg">
                Congratulations! Because you're a valued customer, we've unlocked this exclusive 
                {offer.discount_pct}% discount just for you. Use it before it expires!
              </p>
              
              <div className="mt-auto flex items-center justify-between border-t pt-6">
                <div className="flex items-center gap-3">
                  <div className="w-12 h-12 bg-gray-100 rounded-lg overflow-hidden border">
                    {/* Assuming we can fetch product detail if needed */}
                  </div>
                  <div>
                    <p className="text-xs text-gray-400 font-bold uppercase tracking-tighter">Valid on Product ID</p>
                    <p className="font-bold text-gray-700">#{offer.product_id}</p>
                  </div>
                </div>
                
                <Link 
                  to={`/product/${offer.product_id}`}
                  className="bg-indigo-600 text-white px-6 py-3 rounded-xl font-bold flex items-center gap-2 hover:bg-indigo-700 transition-all transform active:scale-95"
                >
                  Shop Now
                  <ArrowRight size={18} />
                </Link>
              </div>
            </div>
          </div>
        ))}

        {offers?.length === 0 && (
          <div className="bg-gray-50 rounded-3xl p-16 text-center border-2 border-dashed border-gray-200">
            <Ticket className="mx-auto text-gray-300 mb-4" size={64} />
            <h3 className="text-xl font-bold text-gray-900 mb-2">No Active Offers</h3>
            <p className="text-gray-500">Keep exploring to unlock personalized deals!</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default Offers;
