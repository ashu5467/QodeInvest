import React, { useEffect, useState } from 'react'

export default function Home(){
  const [posts, setPosts] = useState([])
  useEffect(()=>{
    fetch('http://localhost:8000/api/posts').then(r=>r.json()).then(setPosts).catch(()=>{})
  },[])

  return (
    <div>
      <div className="card">
        <h3>Get started</h3>
        <p>Read our getting started guide to get the most out of your subscription.</p>
      </div>
      <h2>Latest Posts</h2>
      {posts.map(p=> (
        <div className="card" key={p.id}>
          <div style={{display:'flex', gap: 12, alignItems:'baseline'}}>
            <small>{new Date(p.date).toDateString()}</small>
          </div>
          <h3>{p.title}</h3>
          <p>{p.excerpt}</p>
          <a href={p.url} target="_blank" rel="noreferrer">Read full post →</a>
        </div>
      ))}
    </div>
  )
}
