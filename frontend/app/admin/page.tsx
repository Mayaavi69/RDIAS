"use client"

import Link from "next/link"
import { Button } from "@/components/ui/button"

export default function AdminDashboard() {
    return (
        <div className="flex h-screen">
            <aside className="w-64 bg-gray-900 text-white p-6">
                <h2 className="text-xl font-bold mb-6">Upadhyai Admin</h2>
                <nav className="space-y-2">
                    <Link href="/admin" className="block p-2 rounded hover:bg-gray-800 font-medium">Overview</Link>
                    <Link href="/admin/jobs" className="block p-2 rounded hover:bg-gray-800">Jobs & Companies</Link>
                    <Link href="/admin/students" className="block p-2 rounded hover:bg-gray-800">Students</Link>
                    <Link href="/admin/analytics" className="block p-2 rounded hover:bg-gray-800">Analytics</Link>
                </nav>
            </aside>

            <main className="flex-1 p-8 bg-gray-50">
                <h1 className="text-3xl font-bold mb-8">Admin Overview</h1>

                <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
                    <div className="p-6 bg-white border rounded-lg shadow">
                        <h3 className="text-sm font-medium text-gray-500">Total Students</h3>
                        <div className="text-3xl font-bold">1,240</div>
                    </div>
                    <div className="p-6 bg-white border rounded-lg shadow">
                        <h3 className="text-sm font-medium text-gray-500">Active Jobs</h3>
                        <div className="text-3xl font-bold">45</div>
                    </div>
                    <div className="p-6 bg-white border rounded-lg shadow">
                        <h3 className="text-sm font-medium text-gray-500">Avg Readiness</h3>
                        <div className="text-3xl font-bold text-yellow-600">68%</div>
                    </div>
                    <div className="p-6 bg-white border rounded-lg shadow">
                        <h3 className="text-sm font-medium text-gray-500">Placed</h3>
                        <div className="text-3xl font-bold text-green-600">320</div>
                    </div>
                </div>

                <div className="mt-8">
                    <h2 className="text-xl font-bold mb-4">Recent Activity</h2>
                    <div className="bg-white border rounded-lg shadow p-4">
                        <ul className="space-y-4">
                            <li className="flex justify-between border-b pb-2">
                                <span>New job posted: Software Engineer at TechCorp</span>
                                <span className="text-sm text-gray-500">2 mins ago</span>
                            </li>
                            <li className="flex justify-between border-b pb-2">
                                <span>Student Rahul K. completed Mock Interview</span>
                                <span className="text-sm text-gray-500">15 mins ago</span>
                            </li>
                            <li className="flex justify-between border-b pb-2">
                                <span>Resume Analysis requested by Priya S.</span>
                                <span className="text-sm text-gray-500">1 hour ago</span>
                            </li>
                        </ul>
                    </div>
                </div>
            </main>
        </div>
    )
}
