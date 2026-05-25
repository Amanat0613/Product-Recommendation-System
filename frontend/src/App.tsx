import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import Home from './pages/Home';
import VisualSearch from './pages/VisualSearch';
import ProductDetail from './pages/ProductDetail';
import Offers from './pages/Offers';
import Preferences from './pages/Preferences';
import Profile from './pages/Profile';
import { ShoppingBag, Search, Tag, Bell, User } from 'lucide-react';

const queryClient = new QueryClient();

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <Router>
        <div className="min-h-screen bg-gray-50 flex flex-col">
          <nav className="bg-white shadow-sm sticky top-0 z-50">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
              <div className="flex justify-between h-16 items-center">
                <Link to="/" className="flex items-center gap-2 font-bold text-xl text-indigo-600">
                  <ShoppingBag />
                  <span>AI Reco</span>
                </Link>
                <div className="flex gap-6">
                  <Link to="/search" className="flex items-center gap-1 text-gray-600 hover:text-indigo-600">
                    <Search size={20} />
                    <span>Visual Search</span>
                  </Link>
                  <Link to="/offers" className="flex items-center gap-1 text-gray-600 hover:text-indigo-600">
                    <Tag size={20} />
                    <span>Offers</span>
                  </Link>
                  <Link to="/preferences" className="flex items-center gap-1 text-gray-600 hover:text-indigo-600">
                    <Bell size={20} />
                    <span>Alerts</span>
                  </Link>
                  <Link to="/profile" className="flex items-center gap-1 text-gray-600 hover:text-indigo-600">
                    <User size={20} />
                    <span>Profile</span>
                  </Link>
                </div>
              </div>
            </div>
          </nav>

          <main className="flex-grow max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 w-full">
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/search" element={<VisualSearch />} />
              <Route path="/product/:id" element={<ProductDetail />} />
              <Route path="/offers" element={<Offers />} />
              <Route path="/preferences" element={<Preferences />} />
              <Route path="/profile" element={<Profile />} />
            </Routes>
          </main>

          <footer className="bg-white border-t py-8 text-center text-gray-500">
            <p>© 2026 AI-Powered Product Recommendation System</p>
          </footer>
        </div>
      </Router>
    </QueryClientProvider>
  );
}

export default App;
