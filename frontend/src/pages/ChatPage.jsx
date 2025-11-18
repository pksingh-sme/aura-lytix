import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '../components/ui/button'
import { Card, CardHeader, CardTitle, CardContent } from '../components/ui/card'
import { Input } from '../components/ui/input'
import { ScrollArea } from '../components/ui/scroll-area'

export default function ChatPage() {
  const navigate = useNavigate()
  const [messages, setMessages] = useState([
    {
      id: 1,
      role: 'assistant',
      content: 'Hello! I\'m your AI assistant. How can I help you today?',
      timestamp: new Date()
    }
  ])
  const [inputValue, setInputValue] = useState('')
  const [isSending, setIsSending] = useState(false)

  const handleSend = async () => {
    if (!inputValue.trim()) return
    
    // Add user message
    const userMessage = {
      id: messages.length + 1,
      role: 'user',
      content: inputValue,
      timestamp: new Date()
    }
    
    setMessages(prev => [...prev, userMessage])
    setInputValue('')
    setIsSending(true)
    
    // Simulate AI response
    setTimeout(() => {
      const aiMessage = {
        id: messages.length + 2,
        role: 'assistant',
        content: `I found relevant information in your documents about "${inputValue}". Based on the content, I can help answer your question. Would you like me to provide more details?`,
        timestamp: new Date(),
        sources: [
          { file_id: 'doc1', excerpt: 'Relevant excerpt from document 1...' },
          { file_id: 'doc2', excerpt: 'Relevant excerpt from document 2...' }
        ]
      }
      setMessages(prev => [...prev, aiMessage])
      setIsSending(false)
    }, 1500)
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8 flex justify-between items-center">
          <h1 className="text-3xl font-bold text-gray-900">AI Chat</h1>
          <Button onClick={() => navigate('/dashboard')}>Back to Dashboard</Button>
        </div>
      </header>
      <main>
        <div className="max-w-4xl mx-auto py-6 sm:px-6 lg:px-8">
          <div className="px-4 py-6 sm:px-0">
            <Card>
              <CardHeader>
                <CardTitle>Chat with your Knowledge Base</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="flex flex-col h-[600px]">
                  <ScrollArea className="flex-1 mb-4 p-4 border rounded-lg bg-white">
                    <div className="space-y-4">
                      {messages.map((message) => (
                        <div
                          key={message.id}
                          className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
                        >
                          <div
                            className={`max-w-[80%] rounded-lg p-4 ${
                              message.role === 'user'
                                ? 'bg-blue-500 text-white'
                                : 'bg-gray-100'
                            }`}
                          >
                            <div className="whitespace-pre-wrap">{message.content}</div>
                            {message.sources && (
                              <div className="mt-2 pt-2 border-t border-gray-200">
                                <div className="text-xs font-medium mb-1">Sources:</div>
                                <div className="space-y-1">
                                  {message.sources.map((source, index) => (
                                    <div key={index} className="text-xs text-gray-500">
                                      • {source.excerpt}
                                    </div>
                                  ))}
                                </div>
                              </div>
                            )}
                          </div>
                        </div>
                      ))}
                    </div>
                  </ScrollArea>
                  <div className="flex space-x-2">
                    <Input
                      value={inputValue}
                      onChange={(e) => setInputValue(e.target.value)}
                      onKeyPress={handleKeyPress}
                      placeholder="Ask a question about your documents..."
                      disabled={isSending}
                      className="flex-1"
                    />
                    <Button onClick={handleSend} disabled={isSending || !inputValue.trim()}>
                      {isSending ? 'Sending...' : 'Send'}
                    </Button>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </main>
    </div>
  )
}