import React from 'react';
import Layout from '@theme/Layout';
import ChatWidget from '../components/ChatWidget';

const ChatPage: React.FC = () => {
  return (
    <Layout title="Chat with AI" description="Chat with the AI assistant for the SDD book">
      <div className="container margin-vert--lg">
        <div className="row">
          <div className="col col--12">
            <div className="hero hero--secondary">
              <div className="hero__body">
                <h1 className="hero__title">Chat with the AI Book Assistant</h1>
                <p className="hero__subtitle">
                  Ask questions about the Spec-Driven Development book, and our AI assistant will provide answers based on the book's content.
                </p>
              </div>
            </div>
          </div>
        </div>
        
        <div className="row margin-vert--lg">
          <div className="col col--12">
            <div className="chat-page-container">
              {/* Using the same ChatWidget component but in a dedicated page layout */}
              <ChatWidget />
            </div>
          </div>
        </div>
      </div>
    </Layout>
  );
};

export default ChatPage;