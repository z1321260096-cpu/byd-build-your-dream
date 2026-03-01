'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';

interface Settings {
  current_model: string;
  newapi_base_url: string;
  newapi_api_key: string;
}

export default function SettingsPage() {
  const [settings, setSettings] = useState<Settings>({
    current_model: 'gpt-3.5-turbo',
    newapi_base_url: 'http://localhost:3000/v1',
    newapi_api_key: ''
  });
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState('');

  // 可用模型列表
  const [availableModels, setAvailableModels] = useState<string[]>([]);

  // 加载设置和可用模型
  useEffect(() => {
    const fetchSettings = async () => {
      try {
        const backendUrl = process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000';
        const response = await fetch(`${backendUrl}/api/v1/base/settings`);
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
    fetchAvailableModels();
  }, []);

  // 更新模型
  const handleModelChange = async (modelName: string) => {
    try {
      const backendUrl = process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000';
      const response = await fetch(`${backendUrl}/api/v1/base/settings/model`, {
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

  // 获取可用模型
  const fetchAvailableModels = async () => {
    try {
      const backendUrl = process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000';
      const response = await fetch(`${backendUrl}/api/v1/base/models`);
      if (response.ok) {
        const data = await response.json();
        setAvailableModels(data.models);
      }
    } catch (error) {
      console.error('加载可用模型失败:', error);
      setAvailableModels([]);
    }
  };

  // 更新 NewAPI 设置
  const handleUpdateSettings = async () => {
    try {
      const backendUrl = process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000';
      const response = await fetch(`${backendUrl}/api/v1/base/settings`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(settings),
      });

      if (response.ok) {
        const data = await response.json();
        setMessage(data.message);
        
        // 保存成功后重新获取模型列表
        await fetchAvailableModels();
        
        // 3秒后清除消息
        setTimeout(() => setMessage(''), 3000);
      } else {
        setMessage('更新失败，请稍后再试');
        setTimeout(() => setMessage(''), 3000);
      }
    } catch (error) {
      console.error('更新设置失败:', error);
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
              {availableModels.length > 0 ? (
                availableModels.map(model => (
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
                ))
              ) : (
                <div className="col-span-full flex items-center justify-center py-8 border-2 border-dashed border-gray-300 rounded-lg">
                  <div className="text-center">
                    <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600 mx-auto mb-2"></div>
                    <p className="text-gray-600">加载可用模型中...</p>
                  </div>
                </div>
              )}
            </div>
          </div>

          <div className="mb-6">
            <h3 className="text-lg font-semibold mb-3">NewAPI 配置</h3>
            <div className="space-y-4">
              <div>
                <label className="block text-gray-700 mb-2">NewAPI Base URL</label>
                <input
                  type="text"
                  value={settings.newapi_base_url}
                  onChange={(e) => setSettings({ ...settings, newapi_base_url: e.target.value })}
                  className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
                  placeholder="http://localhost:3000/v1"
                />
              </div>
              <div>
                <label className="block text-gray-700 mb-2">NewAPI API Key</label>
                <input
                  type="text"
                  value={settings.newapi_api_key}
                  onChange={(e) => setSettings({ ...settings, newapi_api_key: e.target.value })}
                  className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
                  placeholder="可选"
                />
              </div>
              <button
                onClick={handleUpdateSettings}
                className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition-colors"
              >
                保存 NewAPI 配置
              </button>
            </div>
          </div>


        </div>
      </div>
    </div>
  );
}
