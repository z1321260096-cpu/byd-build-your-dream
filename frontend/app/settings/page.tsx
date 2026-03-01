'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';

interface Settings {
  current_model: string;
}

export default function SettingsPage() {
  const [settings, setSettings] = useState<Settings>({ current_model: 'gpt-3.5-turbo' });
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState('');

  // 可用模型列表
  const availableModels = [
    'gpt-3.5-turbo',
    'gpt-4',
    'gpt-4o',
  ];

  // 加载设置
  useEffect(() => {
    const fetchSettings = async () => {
      try {
        const response = await fetch('http://localhost:8000/api/v1/base/settings');
        if (response.ok) {
          const data = await response.json();
          setSettings(data);
        }
      } catch (error) {
        console.error('加载设置失败:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchSettings();
  }, []);

  // 更新模型
  const handleModelChange = async (modelName: string) => {
    try {
      const response = await fetch('http://localhost:8000/api/v1/base/settings/model', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ model_name: modelName }),
      });

      if (response.ok) {
        const data = await response.json();
        setMessage(data.message);
        setSettings({ current_model: modelName });
        
        // 3秒后清除消息
        setTimeout(() => setMessage(''), 3000);
      } else {
        setMessage('更新失败，请稍后再试');
        setTimeout(() => setMessage(''), 3000);
      }
    } catch (error) {
      console.error('更新模型失败:', error);
      setMessage('网络错误，请检查连接');
      setTimeout(() => setMessage(''), 3000);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">加载中...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen flex flex-col">
      {/* 导航栏 */}
      <nav className="bg-blue-600 text-white p-4 flex justify-between items-center">
        <h1 className="text-xl font-bold">BYD - 筑梦师</h1>
        <div>
          <Link href="/" className="mr-4 hover:underline">
            聊天
          </Link>
          <span>当前用户：筑梦师</span>
        </div>
      </nav>

      {/* 设置内容 */}
      <div className="flex-1 p-4 max-w-4xl mx-auto w-full">
        <div className="bg-white rounded-lg shadow-md p-6">
          <h2 className="text-2xl font-bold mb-6">设置</h2>
          
          {message && (
            <div className="mb-4 p-3 bg-green-100 text-green-700 rounded-lg">
              {message}
            </div>
          )}

          <div className="mb-6">
            <h3 className="text-lg font-semibold mb-3">AI 模型选择</h3>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              {availableModels.map(model => (
                <button
                  key={model}
                  onClick={() => handleModelChange(model)}
                  className={`p-4 rounded-lg border-2 transition-colors ${settings.current_model === model ? 'border-blue-600 bg-blue-50' : 'border-gray-300 hover:border-blue-300'}`}
                >
                  <div className="font-medium">{model}</div>
                  {settings.current_model === model && (
                    <div className="mt-1 text-sm text-blue-600">当前选择</div>
                  )}
                </button>
              ))}
            </div>
          </div>

          <div className="border-t pt-4">
            <h3 className="text-lg font-semibold mb-3">系统信息</h3>
            <div className="bg-gray-50 p-4 rounded-lg">
              <div className="flex justify-between mb-2">
                <span className="text-gray-600">当前模型：</span>
                <span className="font-medium">{settings.current_model}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-600">用户：</span>
                <span className="font-medium">筑梦师</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
