import React from 'react';

interface Message {
  role: 'user' | 'assistant';
  content: string;
}

export const MessageBubble: React.FC<{ message: Message }> = ({ message }) => {
  const isUser = message.role === 'user';
  
  return (
    <div 
      className={`inline-block px-4 py-3 rounded-2xl shadow-sm border ${
        isUser 
          ? 'bg-blue-600 text-white border-blue-500 rounded-tr-none' 
          : 'bg-white text-slate-800 border-slate-200 rounded-tl-none'
      }`}
    >
      <p className="text-sm md:text-base leading-relaxed whitespace-pre-wrap">
        {message.content}
      </p>
    </div>
  );
};