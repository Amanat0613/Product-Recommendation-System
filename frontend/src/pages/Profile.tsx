import React from 'react';
import { useQuery } from '@tanstack/react-query';
import api, { endpoints } from '../api/client';
import type { User as UserType } from '../types';
import { User, Package, Heart, History, LogOut, ChevronRight, AlertCircle } from 'lucide-react';

const Profile = () => {
  const userId = 1; // demo

  const { data: user, isLoading, isError } = useQuery({
    queryKey: ['user', userId],
    queryFn: async () => {
      try {
        const res = await api.get<UserType>(endpoints.users.detail(userId));
        return res.data;
      } catch (err) {
        // For development/demo: if user not found, return mock data
        return {
          id: 1,
          email: 'test@example.com',
          segment: 'trend-follower',
          created_at: new Date().toISOString()
        };
      }
    },
  });

  const sections = [
    { icon: <Package size={20} />, label: 'My Orders', count: '12 orders' },
    { icon: <Heart size={20} />, label: 'Wishlist', count: '8 items' },
    { icon: <History size={20} />, label: 'Browsing History', count: '45 products' },
  ];

  if (isLoading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  if (isError || !user) {
    return (
      <div className="bg-amber-50 p-8 rounded-2xl text-center border border-amber-200">
        <AlertCircle className="mx-auto text-amber-500 mb-4" size={48} />
        <h2 className="text-amber-800 font-bold text-xl mb-2">Profile Not Found</h2>
        <p className="text-amber-600 mb-6">We couldn't load your profile data. Make sure you are logged in and the backend is running.</p>
        <button 
          onClick={() => window.location.reload()}
          className="bg-amber-600 text-white px-6 py-2 rounded-xl font-bold hover:bg-amber-700 transition-colors"
        >
          Try Again
        </button>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto">
      <div className="bg-white rounded-3xl shadow-sm border p-8 mb-8">
        <div className="flex flex-col md:flex-row items-center gap-8">
          <div className="w-32 h-32 bg-indigo-600 rounded-full flex items-center justify-center text-white text-4xl font-bold shadow-lg shadow-indigo-200">
            {user.email[0].toUpperCase()}
          </div>
          <div className="text-center md:text-left flex-grow">
            <h1 className="text-3xl font-bold text-gray-900 mb-1">{user.email}</h1>
            <div className="flex flex-wrap justify-center md:justify-start gap-3 mt-4">
              <span className="bg-indigo-50 text-indigo-700 px-4 py-1.5 rounded-full text-sm font-bold border border-indigo-100 uppercase tracking-wider">
                {user.segment}
              </span>
              <span className="bg-gray-50 text-gray-500 px-4 py-1.5 rounded-full text-sm font-medium border border-gray-100">
                Joined {new Date(user.created_at).toLocaleDateString('en-US', { month: 'short', year: 'numeric' })}
              </span>
            </div>
          </div>
          <button className="flex items-center gap-2 text-gray-400 hover:text-red-500 font-bold transition-colors">
            <LogOut size={20} />
            Logout
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        {sections.map((section) => (
          <button key={section.label} className="bg-white p-6 rounded-2xl border hover:border-indigo-600 hover:shadow-md transition-all text-left group">
            <div className="text-indigo-600 mb-4 bg-indigo-50 w-fit p-3 rounded-xl group-hover:scale-110 transition-transform">
              {section.icon}
            </div>
            <h3 className="font-bold text-gray-900">{section.label}</h3>
            <p className="text-sm text-gray-500 mt-1">{section.count}</p>
          </button>
        ))}
      </div>

      <div className="bg-white rounded-3xl shadow-sm border overflow-hidden">
        <div className="p-6 border-b">
          <h2 className="font-bold text-lg">Recent Activity</h2>
        </div>
        <div className="divide-y">
          {[1, 2, 3].map((i) => (
            <div key={i} className="p-6 flex items-center justify-between hover:bg-gray-50 transition-colors cursor-pointer group">
              <div className="flex items-center gap-4">
                <div className="w-12 h-12 bg-gray-100 rounded-xl" />
                <div>
                  <p className="font-bold text-gray-900">Viewed Product #{100 + i}</p>
                  <p className="text-sm text-gray-500">{i * 2} hours ago</p>
                </div>
              </div>
              <ChevronRight className="text-gray-300 group-hover:text-indigo-600 transition-colors" />
            </div>
          ))}
        </div>
        <button className="w-full py-4 text-center text-sm font-bold text-indigo-600 hover:bg-indigo-50 transition-colors">
          View All Activity
        </button>
      </div>
    </div>
  );
};

export default Profile;

