// API client for communicating with the backend chat endpoint
// Using a global variable defined in docusaurus.config.js
declare global {
  interface Window {
    BACKEND_URL?: string;
  }
}

const BACKEND_URL = window.BACKEND_URL || 'http://localhost:8000';

interface ChatRequest {
  query: string;
  context_selection?: string;
}

interface ChatResponse {
  response: string;
  sources: string[];
}

/**
 * Sends a chat query to the backend API
 * @param query The user's question/query
 * @param contextSelection Optional context selection parameter
 * @returns Promise resolving to the chat response
 */
export const sendChatQuery = async (
  query: string,
  contextSelection?: string
): Promise<ChatResponse> => {
  try {
    const response = await fetch(`${BACKEND_URL}/api/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        query,
        context_selection: contextSelection,
      }),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    const data: ChatResponse = await response.json();
    return data;
  } catch (error) {
    console.error('Error sending chat query:', error);
    throw error;
  }
};

/**
 * Checks if the backend service is available
 * @returns Promise resolving to true if backend is reachable
 */
export const checkBackendHealth = async (): Promise<boolean> => {
  try {
    const response = await fetch(`${BACKEND_URL}/`);
    return response.ok;
  } catch (error) {
    console.error('Error checking backend health:', error);
    return false;
  }
};