// backend/index.js

const express = require('express')
const cors = require('cors')

const app = express()
const PORT = 5000

app.use(cors())
app.use(express.json())

// temporary in-memory data
let subjects = []
let sessions = []

// ROOT CHECK (http://localhost:5000/)
app.get('/', (req, res) => {
  res.send('Smart Study Scheduler backend is running ✅')
})

// PING CHECK (http://localhost:5000/api/ping)
app.get('/api/ping', (req, res) => {
  res.json({ message: 'Backend is alive 🚀' })
})

// -------- SUBJECT ROUTES --------

// GET all subjects
// GET http://localhost:5000/api/subjects
app.get('/api/subjects', (req, res) => {
  res.json(subjects)
})

// POST new subject
// POST http://localhost:5000/api/subjects
app.post('/api/subjects', (req, res) => {
  const body = req.body

  const subject = {
    id: Date.now(),
    name: body.name || 'Untitled',
    priority: body.priority || 'Medium',
    description: body.description || '',
    chaptersLeft: body.chaptersLeft ?? null,
    nextSession: body.nextSession || ''
  }

  subjects.push(subject)
  res.status(201).json(subject)
})

// DELETE subject
// DELETE http://localhost:5000/api/subjects/:id
app.delete('/api/subjects/:id', (req, res) => {
  const id = Number(req.params.id)
  subjects = subjects.filter(s => s.id !== id)
  res.status(204).end()
})

// -------- SESSION ROUTES --------

// GET all sessions
// GET http://localhost:5000/api/sessions
app.get('/api/sessions', (req, res) => {
  res.json(sessions)
})

// POST new session
// POST http://localhost:5000/api/sessions
app.post('/api/sessions', (req, res) => {
  const body = req.body

  const session = {
    id: Date.now(),
    subject: body.subject,
    topic: body.topic,
    date: body.date,
    time: body.time,
    duration: body.duration || 60,
    datetime: body.datetime || null,
    notified: body.notified || false
  }

  sessions.push(session)
  res.status(201).json(session)
})

// DELETE session
// DELETE http://localhost:5000/api/sessions/:id
app.delete('/api/sessions/:id', (req, res) => {
  const id = Number(req.params.id)
  sessions = sessions.filter(s => s.id !== id)
  res.status(204).end()
})

// -------- START SERVER --------
app.listen(PORT, () => {
  console.log(`Backend running on http://localhost:${PORT}`)
})
