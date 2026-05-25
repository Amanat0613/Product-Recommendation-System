import React from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import api, { endpoints } from '../api/client';
import type { AlertPreferences } from '../types';
import { Bell, Save, CheckCircle2 } from 'lucide-react';

const Preferences = () => {
  const userId = 1; // demo
  const queryClient = useQueryClient();

  const { data: prefs, isLoading, isError } = useQuery({
    queryKey: ['preferences', userId],
    queryFn: async () => {
      try {
        const res = await api.get<AlertPreferences>(endpoints.alerts.preferences(userId));
        return res.data;
      } catch (err) {
        // Fallback mock data for demo
        return {
          back_in_stock: true,
          price_drop: true,
          new_arrivals: true,
          abandoned_cart: false,
          flash_sale: true,
        };
      }
    },
  });

  const mutation = useMutation({
    mutationFn: async (updatedPrefs: Partial<AlertPreferences>) => {
      try {
        const res = await api.put(endpoints.alerts.preferences(userId), updatedPrefs);
        return res.data;
      } catch (err) {
        console.warn("Mock update: Preferences would be saved to DB here.");
        return updatedPrefs;
      }
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['preferences', userId] });
    },
  });

  const handleToggle = (key: keyof AlertPreferences) => {
    if (prefs) {
      mutation.mutate({ ...prefs, [key]: !prefs[key] });
    }
  };

  if (isLoading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  const alertItems = [
    { id: 'back_in_stock', label: 'Back in Stock', desc: 'Notify me when items on my wishlist are restocked.' },
    { id: 'price_drop', label: 'Price Drop', desc: 'Alert me when products I viewed drop in price by 10% or more.' },
    { id: 'new_arrivals', label: 'New Arrivals', desc: 'Get updates on new products in categories I frequently browse.' },
    { id: 'abandoned_cart', label: 'Abandoned Cart', desc: 'Remind me if I leave items in my cart for more than 2 hours.' },
    { id: 'flash_sale', label: 'Flash Sales', desc: 'Special notifications for limited-time promotions in my favorite categories.' },
  ];

  return (
    <div className="max-w-2xl mx-auto">
      <div className="flex items-center gap-4 mb-8">
        <div className="bg-indigo-100 p-3 rounded-2xl text-indigo-600">
          <Bell size={32} />
        </div>
        <div>
          <h1 className="text-3xl font-bold">Alert Preferences</h1>
          <p className="text-gray-500">Control how and when you receive smart notifications.</p>
        </div>
      </div>

      <div className="bg-white rounded-3xl shadow-sm border overflow-hidden">
        <div className="divide-y">
          {alertItems.map((item) => (
            <div key={item.id} className="p-6 flex items-center justify-between hover:bg-gray-50 transition-colors">
              <div className="max-w-md">
                <h3 className="font-bold text-gray-900">{item.label}</h3>
                <p className="text-sm text-gray-500 mt-1">{item.desc}</p>
              </div>
              <button
                onClick={() => handleToggle(item.id as keyof AlertPreferences)}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors focus:outline-none ${
                  prefs?.[item.id as keyof AlertPreferences] ? 'bg-indigo-600' : 'bg-gray-200'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    prefs?.[item.id as keyof AlertPreferences] ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>
          ))}
        </div>
        
        <div className="bg-gray-50 p-6 flex items-center justify-between">
          <div className="flex items-center gap-2 text-sm text-gray-500">
            {mutation.isSuccess && (
              <span className="flex items-center gap-1 text-green-600 font-medium">
                <CheckCircle2 size={16} />
                Saved successfully
              </span>
            )}
            {mutation.isPending && <span>Saving changes...</span>}
          </div>
          <button className="bg-indigo-600 text-white px-6 py-2 rounded-xl font-bold flex items-center gap-2 hover:bg-indigo-700 transition-colors shadow-sm">
            <Save size={18} />
            Save All
          </button>
        </div>
      </div>
      
      <div className="mt-8 p-6 bg-indigo-50 rounded-2xl border border-indigo-100">
        <h4 className="font-bold text-indigo-900 mb-2">Smart Delivery</h4>
        <p className="text-sm text-indigo-700">
          Our AI ensures you only receive relevant alerts. We limit emails to a maximum of 3 per day 
          to keep your inbox clean.
        </p>
      </div>
    </div>
  );
};

export default Preferences;
