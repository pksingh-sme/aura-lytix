import React from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '../components/ui/button'
import { Card, CardHeader, CardTitle, CardDescription, CardContent } from '../components/ui/card'

export default function Dashboard() {
  const navigate = useNavigate()

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8 flex justify-between items-center">
          <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
          <div className="space-x-4">
            <Button onClick={() => navigate('/upload')}>Upload File</Button>
            <Button variant="outline" onClick={() => navigate('/search')}>Search</Button>
            <Button variant="outline" onClick={() => navigate('/chat')}>Chat</Button>
          </div>
        </div>
      </header>
      <main>
        <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
          <div className="px-4 py-6 sm:px-0">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              <Card>
                <CardHeader>
                  <CardTitle>Upload Manager</CardTitle>
                  <CardDescription>Manage your file uploads</CardDescription>
                </CardHeader>
                <CardContent>
                  <p>View and manage all your uploaded files.</p>
                  <Button className="mt-4" onClick={() => navigate('/upload')}>Go to Uploads</Button>
                </CardContent>
              </Card>
              
              <Card>
                <CardHeader>
                  <CardTitle>Video Viewer</CardTitle>
                  <CardDescription>Watch processed videos</CardDescription>
                </CardHeader>
                <CardContent>
                  <p>View videos with transcripts and detected objects.</p>
                  <Button className="mt-4" onClick={() => navigate('/video/sample')}>View Sample</Button>
                </CardContent>
              </Card>
              
              <Card>
                <CardHeader>
                  <CardTitle>Chat Interface</CardTitle>
                  <CardDescription>Chat with your knowledge base</CardDescription>
                </CardHeader>
                <CardContent>
                  <p>Ask questions and get AI-powered answers.</p>
                  <Button className="mt-4" onClick={() => navigate('/chat')}>Start Chatting</Button>
                </CardContent>
              </Card>
              
              <Card>
                <CardHeader>
                  <CardTitle>Semantic Search</CardTitle>
                  <CardDescription>Search your knowledge base</CardDescription>
                </CardHeader>
                <CardContent>
                  <p>Find information using natural language queries.</p>
                  <Button className="mt-4" onClick={() => navigate('/search')}>Search Now</Button>
                </CardContent>
              </Card>
              
              <Card>
                <CardHeader>
                  <CardTitle>Admin Dashboard</CardTitle>
                  <CardDescription>System monitoring and management</CardDescription>
                </CardHeader>
                <CardContent>
                  <p>Monitor system performance and manage users.</p>
                  <Button className="mt-4" onClick={() => navigate('/admin')}>View Dashboard</Button>
                </CardContent>
              </Card>
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}