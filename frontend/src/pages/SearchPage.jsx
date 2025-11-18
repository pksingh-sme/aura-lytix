import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '../components/ui/button'
import { Card, CardHeader, CardTitle, CardDescription, CardContent } from '../components/ui/card'
import { Input } from '../components/ui/input'
import { ScrollArea } from '../components/ui/scroll-area'

export default function SearchPage() {
  const navigate = useNavigate()
  const [query, setQuery] = useState('')
  const [results, setResults] = useState([])
  const [isSearching, setIsSearching] = useState(false)

  const handleSearch = async () => {
    if (!query.trim()) return
    
    setIsSearching(true)
    
    // Simulate search
    setTimeout(() => {
      const sampleResults = [
        {
          id: 1,
          title: 'Machine Learning Fundamentals',
          excerpt: 'Machine learning is a method of data analysis that automates analytical model building. It is a branch of artificial intelligence based on the idea that systems can learn from data...',
          score: 0.95,
          file_id: 'ml-fundamentals.pdf'
        },
        {
          id: 2,
          title: 'Deep Learning Applications',
          excerpt: 'Deep learning is part of a broader family of machine learning methods based on artificial neural networks with representation learning...',
          score: 0.87,
          file_id: 'deep-learning.pdf'
        },
        {
          id: 3,
          title: 'Natural Language Processing',
          excerpt: 'Natural language processing (NLP) is a subfield of linguistics, computer science, and artificial intelligence concerned with the interactions between computers and human language...',
          score: 0.82,
          file_id: 'nlp-guide.docx'
        }
      ]
      setResults(sampleResults)
      setIsSearching(false)
    }, 1000)
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      handleSearch()
    }
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8 flex justify-between items-center">
          <h1 className="text-3xl font-bold text-gray-900">Semantic Search</h1>
          <Button onClick={() => navigate('/dashboard')}>Back to Dashboard</Button>
        </div>
      </header>
      <main>
        <div className="max-w-4xl mx-auto py-6 sm:px-6 lg:px-8">
          <div className="px-4 py-6 sm:px-0">
            <Card className="mb-6">
              <CardHeader>
                <CardTitle>Search Your Knowledge Base</CardTitle>
                <CardDescription>Find information using natural language queries</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="flex space-x-2">
                  <Input
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    onKeyPress={handleKeyPress}
                    placeholder="Enter your search query..."
                    className="flex-1"
                  />
                  <Button onClick={handleSearch} disabled={isSearching}>
                    {isSearching ? 'Searching...' : 'Search'}
                  </Button>
                </div>
              </CardContent>
            </Card>
            
            {results.length > 0 && (
              <Card>
                <CardHeader>
                  <CardTitle>Search Results</CardTitle>
                  <CardDescription>{results.length} results found</CardDescription>
                </CardHeader>
                <CardContent>
                  <ScrollArea className="h-[500px]">
                    <div className="space-y-4">
                      {results.map((result) => (
                        <div key={result.id} className="border rounded-lg p-4 hover:bg-gray-50">
                          <div className="flex justify-between items-start">
                            <h3 className="font-medium text-lg">{result.title}</h3>
                            <span className="text-sm text-gray-500">
                              Relevance: {(result.score * 100).toFixed(0)}%
                            </span>
                          </div>
                          <div className="mt-2 text-gray-600">{result.excerpt}</div>
                          <div className="mt-2 text-sm text-gray-500">File: {result.file_id}</div>
                          <div className="mt-3 flex space-x-2">
                            <Button variant="outline" size="sm">View Document</Button>
                            <Button variant="outline" size="sm">Chat About This</Button>
                          </div>
                        </div>
                      ))}
                    </div>
                  </ScrollArea>
                </CardContent>
              </Card>
            )}
            
            {results.length === 0 && query && !isSearching && (
              <Card>
                <CardContent className="py-8 text-center">
                  <p className="text-gray-500">No results found for "{query}"</p>
                  <Button variant="link" className="mt-2">Try a different search</Button>
                </CardContent>
              </Card>
            )}
          </div>
        </div>
      </main>
    </div>
  )
}