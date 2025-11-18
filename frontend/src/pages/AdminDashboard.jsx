import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '../components/ui/button'
import { Card, CardHeader, CardTitle, CardContent } from '../components/ui/card'
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../components/ui/table'

export default function AdminDashboard() {
  const navigate = useNavigate()
  const [metrics, setMetrics] = useState({
    totalFiles: 0,
    processedFiles: 0,
    failedFiles: 0,
    pendingJobs: 0,
    activeWorkers: 0,
    storageUsed: '0GB',
    avgProcessingTime: '0s'
  })
  const [users, setUsers] = useState([])

  useEffect(() => {
    // Simulate fetching metrics
    setTimeout(() => {
      setMetrics({
        totalFiles: 1247,
        processedFiles: 1189,
        failedFiles: 58,
        pendingJobs: 23,
        activeWorkers: 5,
        storageUsed: '47.2GB',
        avgProcessingTime: '118s'
      })
    }, 500)
    
    // Simulate fetching users
    setTimeout(() => {
      setUsers([
        { id: 1, email: 'admin@example.com', fullName: 'Admin User', lastLogin: '2023-01-15 14:30:00' },
        { id: 2, email: 'user1@example.com', fullName: 'John Doe', lastLogin: '2023-01-14 09:15:00' },
        { id: 3, email: 'user2@example.com', fullName: 'Jane Smith', lastLogin: '2023-01-13 16:45:00' },
        { id: 4, email: 'user3@example.com', fullName: 'Bob Johnson', lastLogin: '2023-01-12 11:20:00' }
      ])
    }, 500)
  }, [])

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8 flex justify-between items-center">
          <h1 className="text-3xl font-bold text-gray-900">Admin Dashboard</h1>
          <Button onClick={() => navigate('/dashboard')}>Back to Dashboard</Button>
        </div>
      </header>
      <main>
        <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
          <div className="px-4 py-6 sm:px-0">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-6">
              <Card>
                <CardHeader>
                  <CardTitle className="text-sm font-medium text-gray-500">Total Files</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="text-3xl font-bold">{metrics.totalFiles}</div>
                </CardContent>
              </Card>
              
              <Card>
                <CardHeader>
                  <CardTitle className="text-sm font-medium text-gray-500">Processed Files</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="text-3xl font-bold">{metrics.processedFiles}</div>
                </CardContent>
              </Card>
              
              <Card>
                <CardHeader>
                  <CardTitle className="text-sm font-medium text-gray-500">Failed Files</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="text-3xl font-bold">{metrics.failedFiles}</div>
                </CardContent>
              </Card>
              
              <Card>
                <CardHeader>
                  <CardTitle className="text-sm font-medium text-gray-500">Pending Jobs</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="text-3xl font-bold">{metrics.pendingJobs}</div>
                </CardContent>
              </Card>
            </div>
            
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
              <Card>
                <CardHeader>
                  <CardTitle>System Metrics</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-4">
                    <div className="flex justify-between">
                      <span>Active Workers</span>
                      <span className="font-medium">{metrics.activeWorkers}</span>
                    </div>
                    <div className="flex justify-between">
                      <span>Storage Used</span>
                      <span className="font-medium">{metrics.storageUsed}</span>
                    </div>
                    <div className="flex justify-between">
                      <span>Avg Processing Time</span>
                      <span className="font-medium">{metrics.avgProcessingTime}</span>
                    </div>
                  </div>
                </CardContent>
              </Card>
              
              <Card>
                <CardHeader>
                  <CardTitle>Recent Activity</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-4">
                    <div className="flex justify-between">
                      <span>User admin@example.com logged in</span>
                      <span className="text-sm text-gray-500">2 hours ago</span>
                    </div>
                    <div className="flex justify-between">
                      <span>File processing completed</span>
                      <span className="text-sm text-gray-500">5 hours ago</span>
                    </div>
                    <div className="flex justify-between">
                      <span>New user registered</span>
                      <span className="text-sm text-gray-500">1 day ago</span>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </div>
            
            <Card>
              <CardHeader>
                <CardTitle>Users</CardTitle>
              </CardHeader>
              <CardContent>
                <Table>
                  <TableHeader>
                    <TableRow>
                      <TableHead>ID</TableHead>
                      <TableHead>Name</TableHead>
                      <TableHead>Email</TableHead>
                      <TableHead>Last Login</TableHead>
                      <TableHead>Actions</TableHead>
                    </TableRow>
                  </TableHeader>
                  <TableBody>
                    {users.map((user) => (
                      <TableRow key={user.id}>
                        <TableCell>{user.id}</TableCell>
                        <TableCell>{user.fullName}</TableCell>
                        <TableCell>{user.email}</TableCell>
                        <TableCell>{user.lastLogin}</TableCell>
                        <TableCell>
                          <Button variant="outline" size="sm">View</Button>
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </CardContent>
            </Card>
          </div>
        </div>
      </main>
    </div>
  )
}