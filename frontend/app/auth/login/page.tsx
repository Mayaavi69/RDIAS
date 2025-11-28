"use client"

import { useState } from "react"
import { useRouter } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import api from "@/lib/api"

export default function LoginPage() {
    const [email, setEmail] = useState("")
    const [password, setPassword] = useState("")
    const router = useRouter()

    const handleLogin = async (e: React.FormEvent) => {
        e.preventDefault()
        try {
            const formData = new FormData()
            formData.append("username", email)
            formData.append("password", password)

            const res = await api.post("/auth/login", formData, {
                headers: { 'Content-Type': 'multipart/form-data' }
            })

            localStorage.setItem("token", res.data.access_token)
            router.push("/dashboard")
        } catch (error) {
            alert("Login failed")
        }
    }

    return (
        <div className="flex h-screen items-center justify-center">
            <form onSubmit={handleLogin} className="w-full max-w-md space-y-4 p-8 border rounded-lg shadow">
                <h1 className="text-2xl font-bold text-center">Login</h1>
                <Input
                    type="email"
                    placeholder="Email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    required
                />
                <Input
                    type="password"
                    placeholder="Password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    required
                />
                <Button type="submit" className="w-full">Login</Button>
            </form>
        </div>
    )
}
