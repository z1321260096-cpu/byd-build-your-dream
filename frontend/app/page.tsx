'use client';

import { useState } from 'react';
import Link from 'next/link';

interface ChatMessage {
  id: number;
  content: string;
  sender: 'user' | 'ai';
}

export default function ChatPage() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState('');

  const handleSend = async () => {
    if (!input.trim()) return;

    // 添加用户消息
    const userMessage: ChatMessage = {
      id: Date.now(),
      content: input,
      sender: 'user',
    };
    setMessages([...messages, userMessage]);
    setInput('');


    try {
      const backendUrl = process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000';
      const response = await fetch(`${backendUrl}/api/v1/base/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: input }),
      });

      if (response.ok) {
        const data = await response.json();
        const aiMessage: ChatMessage = {
          id: Date.now() + 1,
          content: data.response,
          sender: 'ai',
        };
        setMessages(prev => [...prev, aiMessage]);
      } else {
        const aiMessage: ChatMessage = {
          id: Date.now() + 1,
          content: '抱歉，服务器错误，请稍后再试。',
          sender: 'ai',
        };
        setMessages(prev => [...prev, aiMessage]);
      }
    } catch (error) {
      const aiMessage: ChatMessage = {
        id: Date.now() + 1,
        content: '网络错误，请检查连接。',
        sender: 'ai',
      };
      setMessages(prev => [...prev, aiMessage]);
    }
  };

  return (
    <div className="min-h-screen flex flex-col">
      {/* 导航栏 */}
      <nav className="bg-blue-600 text-white p-4 flex justify-between items-center">
        <h1 className="text-xl font-bold">BYD - 筑梦师</h1>
        <div>
          <Link href="/settings" className="mr-4 hover:underline">
            设置
          </Link>
          <span>当前用户：筑梦师</span>
        </div>
      </nav>

      {/* 聊天区域 */}
      <div className="flex-1 p-4 max-w-4xl mx-auto w-full">
        <div className="bg-white rounded-lg shadow-md p-4 h-[70vh] overflow-y-auto mb-4">
          {messages.length === 0 ? (
            <div className="flex items-center justify-center h-full text-gray-500">
              开始聊天吧！
            </div>
          ) : (
            messages.map(message => (
              <div
                key={message.id}
                className={`flex ${message.sender === 'user' ? 'justify-end' : 'justify-start'} mb-4`}
              >
                <div
                  className={`max-w-[80%] p-3 rounded-lg ${message.sender === 'user' ? 'bg-blue-100' : 'bg-gray-100'}`}
                >
                  <p>{message.content}</p>
                </div>
              </div>
            ))
          )}
        </div>

        {/* 输入区域 */}
        <div className="flex">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSend()}
            placeholder="输入消息..."
            className="flex-1 border border-gray-300 rounded-l-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
          <button
            onClick={handleSend}
            className="bg-blue-600 text-white px-6 py-2 rounded-r-lg hover:bg-blue-700 transition-colors"
          >
            发送
          </button>
        </div>
      </div>
    </div>
  );
}
