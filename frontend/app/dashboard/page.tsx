"use client"

import Link from "next/link"
import { Button } from "@/components/ui/button"

export default function DashboardPage() {
    return (
        <div className="flex h-screen">
            {/* Sidebar */}
            <aside className="w-64 bg-gray-100 p-6 border-r">
                <h2 className="text-xl font-bold mb-6">Upadhyai</h2>
                <nav className="space-y-2">
                    <Link href="/dashboard" className="block p-2 rounded hover:bg-gray-200 font-medium">Dashboard</Link>
                    <Link href="/chat" className="block p-2 rounded hover:bg-gray-200">AI Assistant</Link>
                    <Link href="/profile" className="block p-2 rounded hover:bg-gray-200">Profile</Link>
                </nav>
            </aside>

            {/* Main Content */}
            <main className="flex-1 p-8">
                <h1 className="text-3xl font-bold mb-8">Student Dashboard</h1>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                    <div className="p-6 border rounded-lg shadow bg-white">
                        <h3 className="text-lg font-semibold mb-2">Readiness Score</h3>
                        <div className="text-4xl font-bold text-green-600">78%</div>
                        <p className="text-sm text-gray-500 mt-2">Good progress! Focus on technical skills.</p>
                    </div>

                    <div className="p-6 border rounded-lg shadow bg-white">
                        <h3 className="text-lg font-semibold mb-2">Next Task</h3>
                        <p className="font-medium">Mock Interview: Java Basics</p>
                        <Link href="/chat">
                            <Button className="mt-4 w-full" variant="outline">Start Now</Button>
                        </Link>
                    </div>

                    <div className="p-6 border rounded-lg shadow bg-white">
                        <h3 className="text-lg font-semibold mb-2">Job Matches</h3>
                        <div className="text-4xl font-bold text-blue-600">12</div>
                        <p className="text-sm text-gray-500 mt-2">New roles matching your profile.</p>
                    </div>
                </div>
            </main>
        </div>
    )
}
