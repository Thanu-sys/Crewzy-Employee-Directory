import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { getEmployees, deleteEmployee } from '../api';
import AddEmployee from './AddEmployee';

export default function Dashboard() {
  const [employees, setEmployees] = useState([]);
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [showAddForm, setShowAddForm] = useState(false);
  const [selectedEmployee, setSelectedEmployee] = useState(null);
  const navigate = useNavigate();

  const loadEmployees = async (searchQuery = '') => {
    setLoading(true);
    setError('');
    try {
      const data = await getEmployees(searchQuery);
      setEmployees(Array.isArray(data) ? data : []);
    } catch (err) {
      setError('Failed to load employees');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadEmployees();
  }, []);

  const handleSearch = (e) => {
    const query = e.target.value;
    setSearch(query);
    loadEmployees(query);
  };

  const handleDelete = async (id) => {
    if (window.confirm('Are you sure you want to delete this employee?')) {
      try {
        await deleteEmployee(id);
        loadEmployees(search);
      } catch (err) {
        setError('Failed to delete employee');
      }
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    navigate('/');
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900">
      {/* Header */}
      <header className="bg-gradient-to-r from-blue-600 to-purple-600 shadow-lg">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 flex justify-between items-center">
          <div>
            <h1 className="text-4xl font-bold text-white">Crewzy</h1>
            <p className="text-blue-100 text-sm mt-1">Employee Directory Dashboard</p>
          </div>
          <button
            onClick={handleLogout}
            className="px-6 py-2 bg-white text-purple-600 rounded-lg hover:bg-red-100 hover:text-red-600 transition-all duration-200 font-semibold shadow-lg hover:shadow-xl transform hover:scale-105"
          >
            Sign Out
          </button>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {error && (
          <div className="mb-6 p-4 bg-red-500/20 border-l-4 border-red-500 text-red-200 rounded-lg backdrop-blur-sm animate-pulse">
            <p className="font-semibold">Error</p>
            <p className="text-sm">{error}</p>
          </div>
        )}

        {/* Search and Add Button */}
        <div className="mb-8 flex gap-4 items-center flex-col sm:flex-row">
          <div className="flex-1 w-full relative">
            <svg className="absolute left-3 top-3 h-5 w-5 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
            </svg>
            <input
              type="text"
              placeholder="Search employees by name or role..."
              value={search}
              onChange={handleSearch}
              className="w-full pl-10 pr-4 py-3 bg-gray-700 border-2 border-gray-600 text-white placeholder-gray-400 rounded-lg focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200/20 transition-all duration-200"
            />
          </div>
          <button
            onClick={() => setShowAddForm(true)}
            className="px-6 py-3 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-lg hover:shadow-lg hover:shadow-blue-500/50 transition-all duration-200 font-semibold flex items-center gap-2 whitespace-nowrap transform hover:scale-105"
          >
            <span>+</span> Add Employee
          </button>
        </div>

        {/* Add Employee Form Modal */}
        {showAddForm && (
          <AddEmployee
            onSuccess={() => {
              setShowAddForm(false);
              loadEmployees(search);
            }}
            onCancel={() => setShowAddForm(false)}
          />
        )}

        {/* Loading State */}
        {loading && (
          <div className="text-center py-12">
            <div className="inline-block">
              <svg className="animate-spin h-12 w-12 text-blue-500" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
            </div>
            <p className="text-gray-400 mt-4 font-medium">Loading employees...</p>
          </div>
        )}

        {/* Employees List */}
        {!loading && employees.length > 0 && (
          <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
            {employees.map((emp) => (
              <div 
                key={emp.id} 
                className="bg-gradient-to-br from-gray-700 to-gray-800 rounded-xl shadow-lg p-6 hover:shadow-2xl hover:shadow-blue-500/20 transition-all duration-300 border border-gray-600 hover:border-blue-500/50 group"
              >
                <div className="flex items-start justify-between mb-4">
                  <div className="flex-1">
                    <h3 className="text-xl font-bold text-white group-hover:text-blue-300 transition-colors">{emp.name}</h3>
                    <p className="text-gray-400 text-sm flex items-center gap-1 mt-1">
                      <svg className="h-4 w-4" fill="currentColor" viewBox="0 0 20 20"><path d="M2.003 5.884L10 9.882l7.997-3.998A2 2 0 0016 4H4a2 2 0 00-1.997 1.884z"></path><path d="M18 8.118l-8 4-8-4V14a2 2 0 002 2h12a2 2 0 002-2V8.118z"></path></svg>
                      {emp.email}
                    </p>
                  </div>
                  <div className="w-10 h-10 bg-gradient-to-br from-blue-400 to-purple-500 rounded-full flex items-center justify-center">
                    <span className="text-white font-bold text-lg">{emp.name.charAt(0)}</span>
                  </div>
                </div>

                <div className="space-y-3 mb-6 py-4 border-t border-gray-600">
                  <div className="flex items-center gap-2">
                    <span className="inline-block px-3 py-1 bg-blue-500/20 text-blue-300 text-xs font-semibold rounded-full border border-blue-500/30">
                      {emp.role}
                    </span>
                  </div>
                  <p className="text-gray-400 text-sm flex items-center gap-2">
                    <svg className="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" /></svg>
                    Joined: {emp.date_joined}
                  </p>
                </div>

                <div className="flex gap-2">
                  <button
                    onClick={() => setSelectedEmployee(emp)}
                    className="flex-1 px-3 py-2 bg-blue-600/20 text-blue-300 border border-blue-500/50 rounded-lg hover:bg-blue-600/40 hover:border-blue-400 transition-all duration-200 text-sm font-semibold group/btn"
                  >
                    View Details
                  </button>
                  <button
                    onClick={() => handleDelete(emp.id)}
                    className="flex-1 px-3 py-2 bg-red-600/20 text-red-300 border border-red-500/50 rounded-lg hover:bg-red-600/40 hover:border-red-400 transition-all duration-200 text-sm font-semibold"
                  >
                    Delete
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}

        {/* Empty State */}
        {!loading && employees.length === 0 && (
          <div className="text-center py-16 bg-gradient-to-br from-gray-700/50 to-gray-800/50 rounded-xl border-2 border-dashed border-gray-600 backdrop-blur-sm">
            <svg className="mx-auto h-12 w-12 text-gray-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4" />
            </svg>
            <p className="text-gray-400 mt-4 text-lg font-medium">No employees found</p>
            <p className="text-gray-500 text-sm mt-1">Get started by adding your first employee</p>
            <button
              onClick={() => setShowAddForm(true)}
              className="mt-6 px-6 py-3 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-lg hover:shadow-lg hover:shadow-blue-500/50 transition-all duration-200 font-semibold transform hover:scale-105"
            >
              Add First Employee
            </button>
          </div>
        )}
      </main>

      {/* Employee Details Modal */}
      {selectedEmployee && (
        <div className="fixed inset-0 bg-black/70 flex items-center justify-center p-4 z-50 backdrop-blur-sm">
          <div className="bg-gradient-to-br from-gray-700 to-gray-800 rounded-xl shadow-2xl max-w-md w-full p-8 border border-gray-600 animate-in fade-in slide-in-from-bottom-4 duration-300">
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-2xl font-bold text-white">{selectedEmployee.name}</h2>
              <div className="w-12 h-12 bg-gradient-to-br from-blue-400 to-purple-500 rounded-full flex items-center justify-center">
                <span className="text-white font-bold text-xl">{selectedEmployee.name.charAt(0)}</span>
              </div>
            </div>
            <div className="space-y-4 mb-8 py-6 border-t border-gray-600">
              <div className="bg-gray-600/30 p-4 rounded-lg">
                <p className="text-gray-400 text-xs uppercase tracking-wider font-semibold">Email</p>
                <p className="text-white text-sm font-mono mt-1">{selectedEmployee.email}</p>
              </div>
              <div className="bg-gray-600/30 p-4 rounded-lg">
                <p className="text-gray-400 text-xs uppercase tracking-wider font-semibold">Role</p>
                <p className="text-blue-300 text-sm font-semibold mt-1">{selectedEmployee.role}</p>
              </div>
              <div className="bg-gray-600/30 p-4 rounded-lg">
                <p className="text-gray-400 text-xs uppercase tracking-wider font-semibold">Date Joined</p>
                <p className="text-white text-sm mt-1">{selectedEmployee.date_joined}</p>
              </div>
              <div className="bg-gray-600/30 p-4 rounded-lg">
                <p className="text-gray-400 text-xs uppercase tracking-wider font-semibold">Employee ID</p>
                <p className="text-gray-300 text-sm font-mono mt-1">#{selectedEmployee.id}</p>
              </div>
            </div>
            <button
              onClick={() => setSelectedEmployee(null)}
              className="w-full px-4 py-3 bg-gradient-to-r from-gray-600 to-gray-700 text-white rounded-lg hover:from-gray-500 hover:to-gray-600 transition-all duration-200 font-semibold"
            >
              Close
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
