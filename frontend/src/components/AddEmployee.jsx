import { useState } from 'react';
import { createEmployee } from '../api';

export default function AddEmployee({ onSuccess, onCancel }) {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    role: '',
    date_joined: new Date().toISOString().split('T')[0],
    password: 'TempPassword123!',
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      await createEmployee(formData);
      onSuccess();
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to create employee');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black/70 flex items-center justify-center p-4 z-50 backdrop-blur-sm">
      <div className="bg-gradient-to-br from-gray-700 to-gray-800 rounded-xl shadow-2xl max-w-md w-full p-8 border border-gray-600 animate-in fade-in slide-in-from-top-4 duration-300">
        <h2 className="text-3xl font-bold text-white mb-6">Add New Employee</h2>

        {error && (
          <div className="mb-6 p-4 bg-red-500/20 border-l-4 border-red-500 text-red-200 rounded-lg animate-pulse">
            <p className="font-semibold">Validation Error</p>
            <p className="text-sm">{error}</p>
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-5">
          <div>
            <label className="block text-gray-200 font-semibold mb-2 text-sm uppercase tracking-wider">Full Name</label>
            <input
              type="text"
              name="name"
              value={formData.name}
              onChange={handleChange}
              placeholder="John Doe"
              className="w-full px-4 py-3 bg-gray-600 border-2 border-gray-500 text-white placeholder-gray-400 rounded-lg focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200/20 transition-all duration-200"
              required
            />
          </div>

          <div>
            <label className="block text-gray-200 font-semibold mb-2 text-sm uppercase tracking-wider">Email Address</label>
            <input
              type="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              placeholder="john@example.com"
              className="w-full px-4 py-3 bg-gray-600 border-2 border-gray-500 text-white placeholder-gray-400 rounded-lg focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200/20 transition-all duration-200"
              required
            />
          </div>

          <div>
            <label className="block text-gray-200 font-semibold mb-2 text-sm uppercase tracking-wider">Role</label>
            <select
              name="role"
              value={formData.role}
              onChange={handleChange}
              className="w-full px-4 py-3 bg-gray-600 border-2 border-gray-500 text-white rounded-lg focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200/20 transition-all duration-200"
              required
            >
              <option value="" className="text-gray-400">Select a role...</option>
              <option value="Engineer" className="bg-gray-700">Engineer</option>
              <option value="Designer" className="bg-gray-700">Designer</option>
              <option value="Manager" className="bg-gray-700">Manager</option>
              <option value="Admin" className="bg-gray-700">Admin</option>
              <option value="Analyst" className="bg-gray-700">Analyst</option>
            </select>
          </div>

          <div>
            <label className="block text-gray-200 font-semibold mb-2 text-sm uppercase tracking-wider">Date Joined</label>
            <input
              type="date"
              name="date_joined"
              value={formData.date_joined}
              onChange={handleChange}
              className="w-full px-4 py-3 bg-gray-600 border-2 border-gray-500 text-white rounded-lg focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200/20 transition-all duration-200"
              required
            />
          </div>

          <div className="bg-blue-500/10 border border-blue-500/30 p-4 rounded-lg">
            <p className="text-blue-200 text-sm font-medium flex items-start gap-2">
              <svg className="h-5 w-5 flex-shrink-0 mt-0.5" fill="currentColor" viewBox="0 0 20 20"><path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clipRule="evenodd"></path></svg>
              <span>A temporary password will be auto-generated. Employee can change it on first login.</span>
            </p>
          </div>

          <div className="flex gap-3 pt-6">
            <button
              type="button"
              onClick={onCancel}
              className="flex-1 px-4 py-3 bg-gray-600 text-gray-100 rounded-lg hover:bg-gray-700 transition-all duration-200 font-semibold"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="flex-1 px-4 py-3 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-lg hover:shadow-lg hover:shadow-blue-500/50 disabled:opacity-50 transition-all duration-200 font-semibold flex items-center justify-center gap-2"
            >
              {loading ? (
                <>
                  <svg className="animate-spin h-5 w-5" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                  </svg>
                  <span>Adding...</span>
                </>
              ) : (
                <>
                  <svg className="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" /></svg>
                  <span>Add Employee</span>
                </>
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
