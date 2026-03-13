import api from './axios';

/**
 * SIGN UP: Creates a new user in the database
 * Matches FastAPI: POST /api/v1/auth/register
 */
export const signup = async (username, email, password) => {
  const response = await api.post('/api/v1/auth/register', {
    username,
    email,
    password
  });
  return response.data;
};

/**
 * LOGIN: Authenticates user and stores JWT
 * Matches FastAPI: POST /api/v1/auth/login
 */
export const login = async (username, password) => {
  // If your FastAPI uses OAuth2PasswordRequestForm, you might need 
  // URLSearchParams. If it uses a custom Pydantic model, JSON (default) is fine.
  
  const response = await api.post('/api/v1/auth/login', {
    username: username,
    password: password
  });

  // FastAPI standard response usually returns 'access_token' and 'token_type'
  if (response.data.access_token) {
    localStorage.setItem('token', response.data.access_token);
    // Optional: Store user info if your backend returns it
    if (response.data.user) {
      localStorage.setItem('user', JSON.stringify(response.data.user));
    }
  }
  return response.data;
};

/**
 * LOGOUT: Clears session and redirects
 */
export const logout = () => {
  localStorage.removeItem('token');
  localStorage.removeItem('user');
  window.location.href = '/login';
};

/**
 * AUTH CHECK: Helper to see if user is logged in
 */
export const isAuthenticated = () => {
  return !!localStorage.getItem('token');
};