"use client"

import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

export default function AdminJobsPage() {
    const [jobs, setJobs] = useState([
        { id: 1, title: "Software Engineer", company: "TechCorp", status: "Active" },
        { id: 2, title: "Data Analyst", company: "DataWiz", status: "Closed" },
    ])

    return (
        <div className="p-8">
            <div className="flex justify-between items-center mb-6">
                <h1 className="text-2xl font-bold">Manage Jobs</h1>
                <Button>Post New Job</Button>
            </div>

            <div className="bg-white border rounded-lg shadow overflow-hidden">
                <table className="w-full text-left">
                    <thead className="bg-gray-100 border-b">
                        <tr>
                            <th className="p-4">Title</th>
                            <th className="p-4">Company</th>
                            <th className="p-4">Status</th>
                            <th className="p-4">Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {jobs.map((job) => (
                            <tr key={job.id} className="border-b hover:bg-gray-50">
                                <td className="p-4 font-medium">{job.title}</td>
                                <td className="p-4">{job.company}</td>
                                <td className="p-4">
                                    <span className={`px-2 py-1 rounded text-xs ${job.status === 'Active' ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'}`}>
                                        {job.status}
                                    </span>
                                </td>
                                <td className="p-4">
                                    <Button variant="ghost" size="sm">Edit</Button>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    )
}
