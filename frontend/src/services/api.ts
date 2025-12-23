// ================ TEMPORARY TYPES (Add these if types.ts doesn't exist) ================
export interface Todo {
  id: string;
  title: string;
  description?: string;
  status: string;
  user_id: string;
  created_at?: string;
  updated_at?: string;
}

export interface TodoCreate {
  title: string;
  description?: string;
}

export interface TodoUpdate {
  title?: string;
  description?: string;
  status?: string;
}

export interface User {
  id: string;
  email: string;
  name?: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
}

export interface ChatMessage {
  role: 'user' | 'assistant' | 'system';
  content: string;
}
// ======================================================================================

const API_BASE_URL = 'http://localhost:8000'; // Add /api here

// Auth endpoints
export const loginUser = async (email: string, password: string): Promise<AuthResponse> => {
  const response = await fetch(`${API_BASE_URL}/auth/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ 
      // TRY BOTH OPTIONS - Uncomment one at a time
      // Option 1: If backend expects "email" field
      email: email, 
      password: password
      
      // Option 2: If backend expects "username" field
      // username: email,
      // password: password
    }),
  });

  console.log('Login response status:', response.status);
  
  if (!response.ok) {
    const errorText = await response.text();
    console.error('Login error:', errorText);
    throw new Error(`Login failed: ${response.status} ${errorText}`);
  }

  return response.json();
};

export const registerUser = async (email: string, password: string, name?: string): Promise<AuthResponse> => {
  const response = await fetch(`${API_BASE_URL}/auth/register`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ 
      email, 
      password, 
      name 
    }),
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`Registration failed: ${response.status} ${errorText}`);
  }

  return response.json();
};

export const getCurrentUser = async (token: string): Promise<User> => {
  const response = await fetch(`${API_BASE_URL}/auth/me`, {
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    throw new Error('Failed to fetch user');
  }

  return response.json();
};

// Todo endpoints
export const fetchTodos = async (token: string): Promise<Todo[]> => {
  const response = await fetch(`${API_BASE_URL}/todos/`, {
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    throw new Error('Failed to fetch todos');
  }

  return response.json();
};

export const createTodo = async (token: string, todo: TodoCreate): Promise<Todo> => {
  const response = await fetch(`${API_BASE_URL}/todos/`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(todo),
  });

  if (!response.ok) {
    throw new Error('Failed to create todo');
  }

  return response.json();
};

export const updateTodo = async (token: string, id: string, todo: TodoUpdate): Promise<Todo> => {
  const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
    method: 'PUT',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(todo),
  });

  if (!response.ok) {
    throw new Error('Failed to update todo');
  }

  return response.json();
};

export const deleteTodo = async (token: string, id: string): Promise<void> => {
  const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
    method: 'DELETE',
    headers: {
      'Authorization': `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    throw new Error('Failed to delete todo');
  }
};

// Chat endpoints
export const sendChatMessage = async (token: string, message: string): Promise<{response: string}> => {
  const response = await fetch(`${API_BASE_URL}/chat`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ message }),
  });

  if (!response.ok) {
    throw new Error('Failed to send message');
  }

  return response.json();
};

export const fetchChatHistory = async (token: string): Promise<ChatMessage[]> => {
  const response = await fetch(`${API_BASE_URL}/chat/history`, {
    headers: {
      'Authorization': `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    throw new Error('Failed to fetch chat history');
  }

  return response.json();
};

// Test function to debug API
export const testApiConnection = async (): Promise<{status: string}> => {
  const response = await fetch(`${API_BASE_URL.replace('/api', '')}/`);
  return response.json();
};