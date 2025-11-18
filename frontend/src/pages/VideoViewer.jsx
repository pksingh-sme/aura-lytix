import React, { useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Button } from '../components/ui/button'
import { Card, CardHeader, CardTitle, CardContent } from '../components/ui/card'

export default function VideoViewer() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [currentTime, setCurrentTime] = useState(0)
  
  // Sample transcript data
  const transcript = [
    { time: 0, text: "Welcome to the Multimodal Knowledge Studio demonstration." },
    { time: 5, text: "This video shows how our platform processes multimedia content." },
    { time: 10, text: "We use advanced AI models to extract insights from your files." },
    { time: 15, text: "Object detection identifies key elements in your images and videos." },
    { time: 20, text: "Speech-to-text transcription converts audio to searchable text." },
    { time: 25, text: "Semantic search allows you to find information quickly." },
    { time: 30, text: "Our chat interface provides AI-powered assistance." }
  ]
  
  // Sample object detection data
  const objects = [
    { time: 8, label: "Computer", confidence: 0.95, bbox: { x: 100, y: 50, width: 200, height: 150 } },
    { time: 12, label: "Person", confidence: 0.87, bbox: { x: 300, y: 100, width: 150, height: 300 } },
    { time: 18, label: "Document", confidence: 0.92, bbox: { x: 50, y: 200, width: 100, height: 150 } }
  ]

  const handleSeek = (time) => {
    setCurrentTime(time)
    // In a real app, this would seek the video to the specified time
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8 flex justify-between items-center">
          <h1 className="text-3xl font-bold text-gray-900">Video Viewer</h1>
          <Button onClick={() => navigate('/dashboard')}>Back to Dashboard</Button>
        </div>
      </header>
      <main>
        <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
          <div className="px-4 py-6 sm:px-0">
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              <div className="lg:col-span-2">
                <Card>
                  <CardHeader>
                    <CardTitle>Video Player</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="aspect-video bg-gray-200 rounded-lg flex items-center justify-center">
                      <div className="text-center">
                        <div className="text-4xl mb-4">▶️</div>
                        <p>Video Player Placeholder</p>
                        <p className="text-sm text-gray-500 mt-2">Current time: {currentTime}s</p>
                      </div>
                    </div>
                  </CardContent>
                </Card>
                
                <Card className="mt-6">
                  <CardHeader>
                    <CardTitle>Object Detection</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-4">
                      <h3 className="font-medium">Detected Objects:</h3>
                      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                        {objects.map((obj, index) => (
                          <div 
                            key={index} 
                            className="border rounded-lg p-4 cursor-pointer hover:bg-gray-50"
                            onClick={() => handleSeek(obj.time)}
                          >
                            <div className="font-medium">{obj.label}</div>
                            <div className="text-sm text-gray-500">Time: {obj.time}s</div>
                            <div className="text-sm text-gray-500">Confidence: {(obj.confidence * 100).toFixed(1)}%</div>
                          </div>
                        ))}
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </div>
              
              <div>
                <Card>
                  <CardHeader>
                    <CardTitle>Transcript</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-4 max-h-96 overflow-y-auto">
                      {transcript.map((line, index) => (
                        <div 
                          key={index} 
                          className={`p-3 rounded-lg cursor-pointer ${Math.abs(currentTime - line.time) < 2 ? 'bg-blue-100' : 'hover:bg-gray-50'}`}
                          onClick={() => handleSeek(line.time)}
                        >
                          <div className="text-sm font-medium text-blue-600">{line.time}s</div>
                          <div className="mt-1">{line.text}</div>
                        </div>
                      ))}
                    </div>
                  </CardContent>
                </Card>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}