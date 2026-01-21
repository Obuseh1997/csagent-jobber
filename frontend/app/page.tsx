'use client'

import { useState, useEffect, useRef } from 'react'
import styles from './page.module.css'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:5001'

interface Option {
  id: string
  label: string
}

interface Message {
  id: string
  type: 'bot' | 'user'
  content: string
  options?: Option[]
  link?: string
  linkText?: string
  timestamp?: string
  isEnd?: boolean
}

export default function Home() {
  const [messages, setMessages] = useState<Message[]>([])
  const [isLoading, setIsLoading] = useState(false)
  const messagesEndRef = useRef<HTMLDivElement>(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  useEffect(() => {
    fetchWelcome()
  }, [])

  const fetchWelcome = async () => {
    setIsLoading(true)
    try {
      const res = await fetch(`${API_URL}/api/welcome`)
      const data = await res.json()
      setMessages([{
        id: '1',
        type: 'bot',
        content: data.message,
        options: data.options,
        timestamp: 'just now'
      }])
    } catch (error) {
      console.error('Error fetching welcome:', error)
      setMessages([{
        id: '1',
        type: 'bot',
        content: 'Welcome! I\'m having trouble connecting to the server. Please try again later.',
        timestamp: 'just now'
      }])
    }
    setIsLoading(false)
  }

  const handleCategoryClick = async (categoryId: string, categoryLabel: string) => {
    // Add user message
    setMessages(prev => [...prev, {
      id: Date.now().toString(),
      type: 'user',
      content: categoryLabel
    }])

    setIsLoading(true)
    try {
      const res = await fetch(`${API_URL}/api/category/${categoryId}`)
      const data = await res.json()

      setMessages(prev => [...prev, {
        id: (Date.now() + 1).toString(),
        type: 'bot',
        content: data.category.message,
        options: data.subcategories,
        timestamp: 'just now'
      }])
    } catch (error) {
      console.error('Error fetching category:', error)
    }
    setIsLoading(false)
  }

  const handleSubcategoryClick = async (subcategoryId: string, subcategoryLabel: string) => {
    // Add user message
    setMessages(prev => [...prev, {
      id: Date.now().toString(),
      type: 'user',
      content: subcategoryLabel
    }])

    setIsLoading(true)
    try {
      const res = await fetch(`${API_URL}/api/answer/${subcategoryId}`)
      const data = await res.json()

      setMessages(prev => [...prev, {
        id: (Date.now() + 1).toString(),
        type: 'bot',
        content: data.answer,
        link: data.link,
        linkText: data.linkText,
        timestamp: 'just now'
      }])

      // Add follow-up and end message
      setTimeout(() => {
        setMessages(prev => [...prev, {
          id: (Date.now() + 2).toString(),
          type: 'bot',
          content: 'Have questions or want to know more? One of our representatives is ready to help!',
          timestamp: 'just now'
        }])
      }, 500)

      setTimeout(() => {
        setMessages(prev => [...prev, {
          id: (Date.now() + 3).toString(),
          type: 'bot',
          content: 'Your conversation has ended',
          isEnd: true,
          options: [
            { id: 'restart', label: 'Start new conversation' }
          ]
        }])
      }, 1000)
    } catch (error) {
      console.error('Error fetching answer:', error)
    }
    setIsLoading(false)
  }

  const handleOptionClick = (option: Option) => {
    if (option.id === 'restart') {
      setMessages([])
      fetchWelcome()
      return
    }

    // Check if this is a category or subcategory
    const isCategory = option.id === 'quotes_work' || option.id === 'scheduling'

    if (isCategory) {
      handleCategoryClick(option.id, option.label)
    } else {
      handleSubcategoryClick(option.id, option.label)
    }
  }

  return (
    <main className={styles.main}>
      <div className={styles.chatContainer}>
        {/* Header */}
        <div className={styles.header}>
          <button className={styles.headerButton} onClick={() => { setMessages([]); fetchWelcome(); }}>
            ←
          </button>
          <img src="/logo.svg" alt="Jobber" className={styles.logo} />
          <div className={styles.headerText}>
            <h1>Jobber Bot</h1>
            <p>The team can also help</p>
          </div>
          <div className={styles.headerActions}>
            <button className={styles.headerButton}>⋯</button>
            <button className={styles.headerButton}>×</button>
          </div>
        </div>

        {/* Messages */}
        <div className={styles.messages}>
          {messages.map((message) => (
            <div
              key={message.id}
              className={`${styles.message} ${message.type === 'user' ? styles.userMessage : styles.botMessage} ${message.isEnd ? styles.endMessage : ''}`}
            >
              <div className={styles.messageContent}>
                {message.content}
                {message.link && (
                  <div className={styles.linkContainer}>
                    <a href={message.link} target="_blank" rel="noopener noreferrer">
                      {message.linkText || 'Learn more'}
                    </a>
                  </div>
                )}
              </div>
              {message.type === 'bot' && message.timestamp && !message.isEnd && (
                <div className={styles.messageTimestamp}>
                  Jobber Bot • AI Agent • {message.timestamp}
                </div>
              )}
              {message.options && (
                <div className={styles.options}>
                  {message.options.map((option) => (
                    <button
                      key={option.id}
                      className={styles.optionButton}
                      onClick={() => handleOptionClick(option)}
                    >
                      {option.label}
                    </button>
                  ))}
                </div>
              )}
            </div>
          ))}
          {isLoading && (
            <div className={`${styles.message} ${styles.botMessage}`}>
              <div className={styles.typing}>
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        {/* Footer */}
        <div className={styles.footer}>
          <p>Powered by Jobber Support</p>
        </div>
      </div>
    </main>
  )
}
