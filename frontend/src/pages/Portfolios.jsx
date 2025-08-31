import React, { useEffect, useMemo, useState } from 'react'
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, AreaChart, Area, Legend } from 'recharts'

export default function Portfolios(){
  const [returnsRows, setReturnsRows] = useState([])
  const [curve, setCurve] = useState(null)

  useEffect(()=>{
    fetch('http://localhost:8000/api/portfolios/returns').then(r=>r.json()).then(setReturnsRows)
    fetch('http://localhost:8000/api/portfolios/equity-curve').then(r=>r.json()).then(setCurve)
  },[])

  const curveData = useMemo(()=>{
    if(!curve) return []
    return curve.dates.map((d, i)=>({
      date: d, Focused: curve.focused[i], NIFTY50: curve.nifty[i], Drawdown: curve.drawdown[i]
    }))
  }, [curve])

  return (
    <div>
      <div className="card">
        <h3>Trailing Returns</h3>
        <table className="table">
          <thead>
            <tr><th>NAME</th><th>1D</th><th>1W</th><th>1M</th><th>3M</th><th>6M</th><th>1Y</th><th>3Y</th></tr>
          </thead>
          <tbody>
            {returnsRows.map(r => (
              <tr key={r.horizon}>
                <td>{r.horizon}</td>
                <td>{r.Focused}%</td>
                <td>{r.Focused ? r.Focused : '-'}%</td>
                <td>{r['Focused']}%</td>
                <td>{r['Focused']}%</td>
                <td>{r['Focused']}%</td>
                <td>{r['Focused']}%</td>
                <td>{r['Focused']}%</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="card">
        <h3>Equity curve</h3>
        <div style={{width:'100%', height:380}}>
          <ResponsiveContainer>
            <LineChart data={curveData}>
              <XAxis dataKey="date" hide />
              <YAxis />
              <Tooltip />
              <Legend />
              <Line type="monotone" dataKey="Focused" dot={false} />
              <Line type="monotone" dataKey="NIFTY50" dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="card">
        <h3>Drawdown</h3>
        <div style={{width:'100%', height:240}}>
          <ResponsiveContainer>
            <AreaChart data={curveData}>
              <XAxis dataKey="date" hide />
              <YAxis />
              <Tooltip />
              <Area type="monotone" dataKey="Drawdown" />
            </AreaChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  )
}
