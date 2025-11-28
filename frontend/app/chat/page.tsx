"use client"

import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import api from "@/lib/api"

export default function ChatPage() {
    const [messages, setMessages] = useState<{ role: string, content: string }[]>([])
    const [input, setInput] = useState("")
    const [loading, setLoading] = useState(false)

    const sendMessage = async () => {
        if (!input.trim()) return

        const userMsg = { role: "user", content: input }
        setMessages(prev => [...prev, userMsg])
        setInput("")
        setLoading(true)

        try {
            const res = await api.post("/agents/chat", {
                message: userMsg.content,
                session_id: "test-session", // In real app, generate UUID
                context: {}
            })

            // Handle different agent response structures
            let aiContent = ""
            if (res.data.result.response) {
                aiContent = typeof res.data.result.response === 'string'
                    ? res.data.result.response
                    : JSON.stringify(res.data.result.response)
            } else {
                aiContent = JSON.stringify(res.data.result)
            }

            setMessages(prev => [...prev, { role: "ai", content: aiContent }])
        } catch (error) {
            setMessages(prev => [...prev, { role: "ai", content: "Error connecting to AI." }])
        } finally {
            setLoading(false)
        }
    }

    return (
        <div className="flex h-screen flex-col">
            <header className="h-14 border-b flex items-center px-6 font-semibold">
                AI Assistant
            </header>

            <div className="flex-1 overflow-y-auto p-6 space-y-4">
                {messages.map((m, i) => (
                    <div key={i} className={`flex ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                        <div className={`max-w-[80%] p-3 rounded-lg ${m.role === 'user' ? 'bg-blue-600 text-white' : 'bg-gray-100'}`}>
                            {m.content}
                        </div>
                    </div>
                ))}
                {loading && <div className="text-sm text-gray-500">AI is thinking...</div>}
            </div>

            <div className="p-4 border-t flex gap-2">
                <Input
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyDown={(e) => e.key === 'Enter' && sendMessage()}
                    placeholder="Type a message..."
                />
                <Button onClick={sendMessage}>Send</Button>
            </div>
        </div>
    )
}
