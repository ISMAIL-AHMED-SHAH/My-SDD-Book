import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import ChatWidget from '../ChatWidget';

// Mock the chat API service
jest.mock('../../services/chat_api', () => ({
  sendChatQuery: jest.fn(),
}));

import { sendChatQuery } from '../../services/chat_api';

describe('ChatWidget Component', () => {
  beforeEach(() => {
    (sendChatQuery as jest.MockedFunction<typeof sendChatQuery>).mockClear();
  });

  test('renders chat widget toggle button initially', () => {
    render(<ChatWidget />);
    
    const toggleButton = screen.getByText('💬 AI Assistant');
    expect(toggleButton).toBeInTheDocument();
    expect(toggleButton).toHaveClass('chat-toggle-button');
  });

  test('toggles chat interface when button is clicked', () => {
    render(<ChatWidget />);
    
    const toggleButton = screen.getByText('💬 AI Assistant');
    fireEvent.click(toggleButton);
    
    expect(screen.getByText('AI Book Assistant')).toBeInTheDocument();
    expect(screen.getByPlaceholderText('Ask about the book...')).toBeInTheDocument();
    
    fireEvent.click(screen.getByText('×'));
    expect(screen.getByText('💬 AI Assistant')).toBeInTheDocument();
  });

  test('allows user to enter and send a message', async () => {
    // Mock the API response
    (sendChatQuery as jest.MockedFunction<typeof sendChatQuery>)
      .mockResolvedValueOnce({
        response: 'This is a test response',
        sources: ['test-source.md'],
      });

    render(<ChatWidget />);
    
    // Open the chat
    fireEvent.click(screen.getByText('💬 AI Assistant'));
    
    // Enter a message
    const input = screen.getByPlaceholderText('Ask about the book...');
    fireEvent.change(input, { target: { value: 'Hello, AI!' } });
    
    // Send the message
    fireEvent.click(screen.getByText('Send'));
    
    // Wait for the response to appear
    await waitFor(() => {
      expect(screen.getByText('Hello, AI!')).toBeInTheDocument();
      expect(screen.getByText('This is a test response')).toBeInTheDocument();
    });
  });

  test('shows typing indicator when loading', async () => {
    // Mock a delayed API response
    (sendChatQuery as jest.MockedFunction<typeof sendChatQuery>)
      .mockImplementation(() => new Promise((resolve) => {
        setTimeout(() => resolve({ response: 'Delayed response', sources: [] }), 100);
      }));

    render(<ChatWidget />);
    
    // Open the chat
    fireEvent.click(screen.getByText('💬 AI Assistant'));
    
    // Enter and send a message
    const input = screen.getByPlaceholderText('Ask about the book...');
    fireEvent.change(input, { target: { value: 'Test message' } });
    fireEvent.click(screen.getByText('Send'));
    
    // Check that loading indicator appears
    expect(screen.getByText(/typing-indicator/)).toBeInTheDocument();
    
    // Wait for the response to appear
    await waitFor(() => {
      expect(screen.getByText('Delayed response')).toBeInTheDocument();
    });
  });

  test('handles API errors gracefully', async () => {
    // Mock an API error
    (sendChatQuery as jest.MockedFunction<typeof sendChatQuery>)
      .mockRejectedValueOnce(new Error('API Error'));

    render(<ChatWidget />);
    
    // Open the chat
    fireEvent.click(screen.getByText('💬 AI Assistant'));
    
    // Enter and send a message
    const input = screen.getByPlaceholderText('Ask about the book...');
    fireEvent.change(input, { target: { value: 'Test message' } });
    fireEvent.click(screen.getByText('Send'));
    
    // Wait for the error message to appear
    await waitFor(() => {
      expect(screen.getByText('Sorry, I encountered an error processing your request. Please try again.')).toBeInTheDocument();
    });
  });

  test('disables send button when input is empty', () => {
    render(<ChatWidget />);
    
    // Open the chat
    fireEvent.click(screen.getByText('💬 AI Assistant'));
    
    // Initially, the send button should be disabled
    const sendButton = screen.getByText('Send');
    expect(sendButton).toBeDisabled();
    
    // Type something
    const input = screen.getByPlaceholderText('Ask about the book...');
    fireEvent.change(input, { target: { value: 'Hello' } });
    
    // Now the send button should be enabled
    expect(sendButton).not.toBeDisabled();
    
    // Clear the input
    fireEvent.change(input, { target: { value: '' } });
    
    // Send button should be disabled again
    expect(sendButton).toBeDisabled();
  });

  test('allows sending message with Enter key', async () => {
    (sendChatQuery as jest.MockedFunction<typeof sendChatQuery>)
      .mockResolvedValueOnce({
        response: 'Response to enter key',
        sources: [],
      });

    render(<ChatWidget />);
    
    // Open the chat
    fireEvent.click(screen.getByText('💬 AI Assistant'));
    
    // Enter a message
    const input = screen.getByPlaceholderText('Ask about the book...');
    fireEvent.change(input, { target: { value: 'Message with Enter' } });
    
    // Press Enter (with shiftKey to ensure we're not triggering a new line)
    fireEvent.keyPress(input, { key: 'Enter', code: 'Enter' });
    
    // Wait for the response to appear
    await waitFor(() => {
      expect(screen.getByText('Message with Enter')).toBeInTheDocument();
      expect(screen.getByText('Response to enter key')).toBeInTheDocument();
    });
  });
});