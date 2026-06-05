<template>
  <div class="min-h-screen bg-gradient-to-br from-indigo-900 via-slate-900 to-emerald-900 text-white relative">
    <!-- (1) Notification toast (bottom-right) -->
    <div
      v-if="notification.visible"
      class="fixed bottom-4 right-4 max-w-xs w-full sm:max-w-sm rounded-2xl border border-slate-700 bg-slate-900/95 shadow-2xl p-3 sm:p-4 flex gap-3 items-start z-50"
    >
      <div class="text-xl pt-0.5">
        {{ notificationEmoji }}
      </div>
      <div class="flex-1">
        <p class="text-[11px] uppercase tracking-[0.14em] text-slate-400 mb-1">
          {{ notificationLabel }}
        </p>
        <p class="text-sm text-slate-50">
          {{ notification.message }}
        </p>
      </div>
      <button
        class="text-slate-400 hover:text-slate-100 text-xs mt-1"
        @click="notification.visible = false"
      >
        ✕
      </button>
    </div>

    <!-- (2) AUTH SCREEN -->
    <div v-if="screen === 'auth'" class="flex items-center justify-center px-4 py-10">
      <div class="w-full max-w-md bg-slate-900/70 border border-slate-700 rounded-2xl shadow-2xl p-8 backdrop-blur">
        <h1 class="text-3xl font-bold text-white text-center mb-2">
          Smart Study Scheduler
        </h1>

        <p class="text-slate-300 text-sm text-center mb-6" v-if="mode === 'login'">
          Login to continue your study plan 📚
        </p>
        <p class="text-slate-300 text-sm text-center mb-6" v-else>
          Create your account to start scheduling your study 📚
        </p>

        <form class="space-y-4" @submit.prevent="handleSubmit">
          <!-- name (signup only) -->
          <div v-if="mode === 'signup'">
            <label class="block text-sm font-medium text-slate-200 mb-1">
              Full name
            </label>
            <input
              v-model="name"
              type="text"
              placeholder="Your name"
              class="w-full px-3 py-2 rounded-lg bg-slate-800 border border-slate-700 text-white text-sm
                     focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
            />
          </div>

          <!-- email -->
          <div>
            <label class="block text-sm font-medium text-slate-200 mb-1">
              Email
            </label>
            <input
              v-model="email"
              type="email"
              placeholder="you@example.com"
              class="w-full px-3 py-2 rounded-lg bg-slate-800 border border-slate-700 text-white text-sm
                     focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
            />
          </div>

          <!-- password -->
          <div>
            <label class="block text-sm font-medium text-slate-200 mb-1">
              Password
            </label>
            <input
              v-model="password"
              type="password"
              placeholder="••••••••"
              class="w-full px-3 py-2 rounded-lg bg-slate-800 border border-slate-700 text-white text-sm
                     focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
            />
          </div>

          <!-- confirm password (signup only) -->
          <div v-if="mode === 'signup'">
            <label class="block text-sm font-medium text-slate-200 mb-1">
              Confirm password
            </label>
            <input
              v-model="confirmPassword"
              type="password"
              placeholder="Re-enter password"
              class="w-full px-3 py-2 rounded-lg bg-slate-800 border border-slate-700 text-white text-sm
                     focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
            />
          </div>

          <!-- bottom row -->
          <div class="flex items-center justify-between text-sm">
            <label
              v-if="mode === 'login'"
              class="inline-flex items-center gap-2 text-slate-300"
            >
              <input type="checkbox" class="rounded border-slate-600 bg-slate-800" />
              <span>Remember me</span>
            </label>

            <span v-else class="text-xs text-slate-400">
              By signing up, you agree to our terms.
            </span>

            <button
              v-if="mode === 'login'"
              type="button"
              class="text-indigo-300 hover:text-indigo-100"
            >
              Forgot password?
            </button>
          </div>

          <!-- submit -->
          <button
            type="submit"
            class="w-full py-2.5 rounded-lg bg-indigo-500 hover:bg-indigo-600 text-white font-medium
                   text-sm tracking-wide transition active:scale-[0.99]"
          >
            {{ mode === 'login' ? 'Log in' : 'Sign up' }}
          </button>

          <!-- divider -->
          <div class="flex items-center gap-3 my-2">
            <div class="h-px flex-1 bg-slate-700"></div>
            <span class="text-xs text-slate-400 uppercase tracking-wide">or</span>
            <div class="h-px flex-1 bg-slate-700"></div>
          </div>

          <!-- switch login/signup -->
          <p
            v-if="mode === 'login'"
            class="text-center text-sm text-slate-300"
          >
            New here?
            <button
              type="button"
              class="text-indigo-300 hover:text-indigo-100 font-medium"
              @click="mode = 'signup'"
            >
              Create an account
            </button>
          </p>

          <p
            v-else
            class="text-center text-sm text-slate-300"
          >
            Already have an account?
            <button
              type="button"
              class="text-indigo-300 hover:text-indigo-100 font-medium"
              @click="mode = 'login'"
            >
              Back to login
            </button>
          </p>
        </form>
      </div>
    </div>

    <!-- (3) DASHBOARD -->
    <div v-else class="min-h-screen px-4 py-6 md:px-10 md:py-8">
      <!-- header -->
      <header class="flex flex-col gap-4 md:flex-row md:items-center md:justify-between mb-6">
        <div>
          <h2 class="text-2xl md:text-3xl font-bold tracking-tight">
            Hi, {{ displayName }} 👋
          </h2>
          <p class="text-slate-200/80 text-sm md:text-base">
            Here’s your study overview for today.
          </p>
        </div>
        <button
          class="text-xs md:text-sm px-4 py-2 rounded-full border border-slate-600/70 bg-slate-900/60 hover:bg-slate-800/80 transition"
          @click="logout"
        >
          Logout
        </button>
      </header>

      <!-- main grid -->
      <main class="grid gap-5 lg:grid-cols-3">
        <!-- LEFT: focus + subjects -->
        <section class="space-y-5 lg:col-span-2">
          <!-- focus card -->
          <div class="rounded-2xl p-5 bg-gradient-to-r from-indigo-500/80 via-sky-500/80 to-emerald-500/80 shadow-xl">
            <p class="text-xs uppercase tracking-[0.2em] text-white/80 mb-1">
              Today’s focus
            </p>
            <h3 class="text-xl md:text-2xl font-semibold mb-2">
              {{ todayFocus.title }}
            </h3>
            <p class="text-sm md:text-base text-white/90 mb-4">
              {{ todayFocus.description }}
            </p>
            <div class="flex flex-wrap items-center gap-3 text-xs">
              <span class="px-3 py-1 rounded-full bg-black/20 border border-white/20">
                ⏱ {{ todayFocus.duration }} hrs planned
              </span>
              <span class="px-3 py-1 rounded-full bg-black/15 border border-white/15">
                📚 {{ todayFocus.subjects }} subjects
              </span>
            </div>
          </div>

          <!-- subjects section -->
          <div class="space-y-4">
            <!-- subject cards -->
            <div class="grid gap-4 sm:grid-cols-2">
              <div
                v-if="subjects.length === 0"
                class="sm:col-span-2 rounded-2xl p-4 border border-dashed border-slate-600 bg-slate-900/60 text-sm text-slate-200"
              >
                No subjects added yet. Start by adding your first subject on the right ➕
              </div>

              <div
                v-for="subject in subjects"
                :key="subject.id"
                class="rounded-2xl p-4 shadow-lg border border-slate-700/60 bg-slate-900/70"
              >
                <div class="flex items-center justify-between mb-2">
                  <h4 class="font-semibold text-base md:text-lg">
                    {{ subject.name }}
                  </h4>
                  <div class="flex items-center gap-2">
                    <span
                      class="text-xs px-2 py-1 rounded-full"
                      :class="subject.tagColor"
                    >
                      {{ subject.priority }}
                    </span>
                    <button
                      type="button"
                      class="text-[11px] text-slate-500 hover:text-red-400"
                      @click.stop="deleteSubject(subject.id)"
                      title="Remove subject"
                    >
                      ✕
                    </button>
                  </div>
                </div>

                <p class="text-xs text-slate-300 mb-3">
                  {{ subject.description || 'No description added.' }}
                </p>
                <div class="flex items-center justify-between text-xs text-slate-200/80">
                  <span v-if="subject.chaptersLeft !== null">
                    Chapters left: <b>{{ subject.chaptersLeft }}</b>
                  </span>
                  <span v-else>
                    Chapters left: <b>—</b>
                  </span>
                  <span>{{ subject.nextSession || 'Next session not set' }}</span>
                </div>
              </div>
            </div>

            <!-- add subject form -->
            <div class="rounded-2xl p-4 bg-slate-900/80 border border-slate-700/70 shadow-lg">
              <h3 class="text-base md:text-lg font-semibold mb-3">
                Add a subject 📚
              </h3>
              <form class="space-y-3 text-xs md:text-sm" @submit.prevent="addSubject">
                <div>
                  <label class="block mb-1 text-slate-100">Subject name</label>
                  <input
                    v-model="newSubjectName"
                    type="text"
                    placeholder="e.g. DSA, AI, DBMS..."
                    class="w-full px-2 py-1.5 rounded-md bg-slate-800 border border-slate-600 text-white
                           focus:outline-none focus:ring-1 focus:ring-indigo-400"
                  />
                </div>

                <div>
                  <label class="block mb-1 text-slate-100">Priority</label>
                  <select
                    v-model="newSubjectPriority"
                    class="w-full px-2 py-1.5 rounded-md bg-slate-800 border border-slate-600 text-white
                           text-xs focus:outline-none focus:ring-1 focus:ring-indigo-400"
                  >
                    <option value="Medium">Medium</option>
                    <option value="High">High</option>
                    <option value="Low">Low</option>
                    <option value="Just tracking">Just tracking</option>
                  </select>
                </div>

                <div>
                  <label class="block mb-1 text-slate-100">Short description (optional)</label>
                  <input
                    v-model="newSubjectDescription"
                    type="text"
                    placeholder="e.g. Focus on Unit 1 & 2"
                    class="w-full px-2 py-1.5 rounded-md bg-slate-800 border border-slate-600 text-white
                           focus:outline-none focus:ring-1 focus:ring-indigo-400"
                  />
                </div>

                <div class="grid grid-cols-2 gap-2">
                  <div>
                    <label class="block mb-1 text-slate-100">Chapters left (optional)</label>
                    <input
                      v-model.number="newSubjectChapters"
                      type="number"
                      min="0"
                      class="w-full px-2 py-1.5 rounded-md bg-slate-800 border border-slate-600 text-white
                             text-xs focus:outline-none focus:ring-1 focus:ring-indigo-400"
                    />
                  </div>
                  <div>
                    <label class="block mb-1 text-slate-100">Next session text (optional)</label>
                    <input
                      v-model="newSubjectNextSession"
                      type="text"
                      placeholder="e.g. Today • 7 PM"
                      class="w-full px-2 py-1.5 rounded-md bg-slate-800 border border-slate-600 text-white
                             text-xs focus:outline-none focus:ring-1 focus:ring-indigo-400"
                    />
                  </div>
                </div>

                <button
                  type="submit"
                  class="w-full mt-1 py-2 rounded-md bg-indigo-500 hover:bg-indigo-600 text-white font-medium text-xs md:text-sm transition"
                >
                  Save subject
                </button>
              </form>
            </div>
          </div>
        </section>

        <!-- RIGHT: tasks + sessions -->
        <section class="space-y-5">
          <!-- tasks -->
          <div class="rounded-2xl p-4 bg-slate-900/80 border border-slate-700/70 shadow-lg">
            <h3 class="text-base md:text-lg font-semibold mb-3 flex items-center justify-between">
              Today’s tasks
              <span class="text-xs text-slate-300">
                {{ completedTasks }}/{{ todayTasks.length }} done
              </span>
            </h3>

            <div class="space-y-2 max-h-60 overflow-y-auto pr-1">
              <label
                v-for="task in todayTasks"
                :key="task.id"
                class="flex items-start gap-2 rounded-xl px-2 py-2 hover:bg-slate-800/80 cursor-pointer text-xs md:text-sm"
              >
                <input
                  type="checkbox"
                  v-model="task.completed"
                  class="mt-[3px] rounded border-slate-600 bg-slate-900"
                  @change="onTaskToggle(task)"
                />
                <div class="flex-1">
                  <p :class="task.completed ? 'line-through text-slate-400' : ''">
                    {{ task.title }}
                  </p>
                  <p class="text-[11px] text-slate-400">
                    {{ task.subject }} • {{ task.duration }} mins
                  </p>
                </div>
              </label>
            </div>
          </div>

          <!-- sessions -->
          <div class="rounded-2xl p-4 bg-emerald-500/15 border border-emerald-500/50 shadow-lg">
            <h3 class="text-base md:text-lg font-semibold mb-3">
              Upcoming sessions ⏳
            </h3>

            <div class="space-y-2 text-xs md:text-sm mb-3 max-h-52 overflow-y-auto pr-1">
              <div
                v-if="upcomingSessions.length === 0"
                class="rounded-xl px-3 py-2 bg-slate-900/60 border border-slate-700/80 text-slate-200"
              >
                No sessions scheduled yet. Add your first one below 👇
              </div>

              <div
                v-for="session in upcomingSessions"
                :key="session.id"
                class="flex items-center justify-between rounded-xl px-3 py-2 bg-slate-900/60 border border-slate-700/80"
              >
                <div>
                  <p class="font-medium">
                    {{ session.subject }}
                  </p>
                  <p class="text-[11px] text-slate-300">
                    {{ session.topic }}
                  </p>
                </div>
                <div class="flex flex-col items-end gap-1 text-right text-[11px] text-slate-200">
                  <div>
                    <p>{{ session.date }} • {{ session.time }}</p>
                    <p>{{ session.duration }} mins</p>
                    <p v-if="session.notified" class="text-[10px] text-emerald-300 mt-0.5">
                      notified
                    </p>
                  </div>
                  <button
                    type="button"
                    class="text-[11px] text-slate-400 hover:text-red-400"
                    @click.stop="deleteSession(session.id)"
                    title="Remove session"
                  >
                    remove
                  </button>
                </div>
              </div>
            </div>

            <button
              type="button"
              class="w-full text-xs md:text-sm py-2 rounded-lg border border-emerald-400/70 bg-emerald-500/20 hover:bg-emerald-500/40 transition mb-2"
              @click="showAddSession = !showAddSession"
            >
              {{ showAddSession ? 'Close session form' : '+ Add study session' }}
            </button>

            <form
              v-if="showAddSession"
              class="mt-2 space-y-2 text-xs md:text-sm bg-slate-900/70 border border-slate-700 rounded-xl p-3"
              @submit.prevent="addSession"
            >
              <div>
                <label class="block mb-1 text-slate-100">Subject</label>
                <input
                  v-model="newSessionSubject"
                  type="text"
                  placeholder="e.g. AI, DSA"
                  class="w-full px-2 py-1.5 rounded-md bg-slate-800 border border-slate-600 text-white
                         focus:outline-none focus:ring-1 focus:ring-emerald-400"
                />
              </div>

              <div>
                <label class="block mb-1 text-slate-100">Topic</label>
                <input
                  v-model="newSessionTopic"
                  type="text"
                  placeholder="e.g. Unit 1 revision"
                  class="w-full px-2 py-1.5 rounded-md bg-slate-800 border border-slate-600 text-white
                         focus:outline-none focus:ring-1 focus:ring-emerald-400"
                />
              </div>

              <div class="grid grid-cols-2 gap-2">
                <div>
                  <label class="block mb-1 text-slate-100">Date</label>
                  <input
                    v-model="newSessionDate"
                    type="date"
                    class="w-full px-2 py-1.5 rounded-md bg-slate-800 border border-slate-600 text-white
                           text-xs focus:outline-none focus:ring-1 focus:ring-emerald-400"
                  />
                </div>
                <div>
                  <label class="block mb-1 text-slate-100">Time</label>
                  <input
                    v-model="newSessionTime"
                    type="time"
                    class="w-full px-2 py-1.5 rounded-md bg-slate-800 border border-slate-600 text-white
                           text-xs focus:outline-none focus:ring-1 focus:ring-emerald-400"
                  />
                </div>
              </div>

              <div>
                <label class="block mb-1 text-slate-100">Duration (mins)</label>
                <input
                  v-model.number="newSessionDuration"
                  type="number"
                  min="10"
                  max="300"
                  class="w-full px-2 py-1.5 rounded-md bg-slate-800 border border-slate-600 text-white
                         text-xs focus:outline-none focus:ring-1 focus:ring-emerald-400"
                />
              </div>

              <button
                type="submit"
                class="w-full mt-1 py-2 rounded-md bg-emerald-500 hover:bg-emerald-600 text-white font-medium text-xs md:text-sm transition"
              >
                Save session with reminder
              </button>
            </form>
          </div>
        </section>
      </main>
    </div>
  </div>
</template>

<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'

const API_BASE = 'http://localhost:5000/api'

/* AUTH */
const screen = ref('auth')
const mode = ref('login')
const name = ref('')
const email = ref('')
const password = ref('')
const confirmPassword = ref('')

const displayName = computed(() => {
  if (name.value.trim()) return name.value.trim()
  if (email.value.trim()) return email.value.split('@')[0]
  return 'Student'
})

/* TODAY FOCUS */
const todayFocus = ref({
  title: 'Plan your own perfect study day',
  description: 'Add your subjects and sessions on the right. Keep it realistic and focus on consistency over perfection.',
  duration: 3,
  subjects: 2
})

/* SUBJECTS */
const subjects = ref([])
const newSubjectName = ref('')
const newSubjectPriority = ref('Medium')
const newSubjectDescription = ref('')
const newSubjectChapters = ref(null)
const newSubjectNextSession = ref('')

/* TASKS */
const todayTasks = ref([
  { id: 1, title: 'Plan your study sessions for today', subject: 'Planning', duration: 15, completed: false },
  { id: 2, title: 'Do at least 1 focused study block', subject: 'Any subject', duration: 30, completed: false }
])
const completedTasks = computed(() => todayTasks.value.filter(t => t.completed).length)

/* SESSIONS */
const upcomingSessions = ref([])
const showAddSession = ref(false)
const newSessionSubject = ref('')
const newSessionTopic = ref('')
const newSessionDate = ref('')
const newSessionTime = ref('')
const newSessionDuration = ref(60)

/* NOTIFICATIONS */
const notification = ref({
  visible: false,
  type: 'motivational',
  message: ''
})
const hideNotificationTimeout = ref(null)

const notificationMessages = {
  flirty: [
    'Focus looks good on you ngl 😌',
    'Brains + effort? Kinda attractive combo 😏',
    'You and productivity? lowkey a power couple rn 💫'
  ],
  motivational: [
    'Tiny steps > no steps. You’re moving, that’s what matters ✨',
    'Future you is already proud of this version of you 💙',
    'You don’t need to be perfect, just consistent. And you are.'
  ],
  serious: [
    'Discipline hits harder than motivation. Keep going.',
    'This is how toppers are made – one focused block at a time.',
    'Nothing changes if nothing changes. You’re changing things rn.'
  ],
  funny: [
    'Look at you using your brain and stuff 😂',
    'Procrastination left the chat for a sec 👋',
    'CPU usage: 2% phone, 98% brain. Love that for you.'
  ],
  casual: [
    'Nice, one more thing off your plate 👍',
    'Clean move. Your schedule is looking healthier already.',
    'That’s a comfy W, keep stacking them.'
  ],
  spicy: [
    'You just slapped procrastination in the face 😈',
    'Not you actually being productive… I’m impressed 🔥',
    'Someone’s in their studious era fr 🔥'
  ],
  genz: [
    'No cap, that was a W move 🏆',
    'You ate that study block up, zero crumbs 🤌',
    'Main character energy unlocked rn ✨'
  ]
}

const notificationLabel = computed(() => {
  switch (notification.value.type) {
    case 'flirty': return 'Flirty boost'
    case 'motivational': return 'Motivation drop'
    case 'serious': return 'Serious mode'
    case 'funny': return 'Tiny joke break'
    case 'casual': return 'Chill reminder'
    case 'spicy': return 'Spicy update'
    case 'genz': return 'Gen Z commentary'
    default: return 'Update'
  }
})

const notificationEmoji = computed(() => {
  switch (notification.value.type) {
    case 'flirty': return '😏'
    case 'motivational': return '✨'
    case 'serious': return '📌'
    case 'funny': return '😂'
    case 'casual': return '🙂'
    case 'spicy': return '😈'
    case 'genz': return '💅'
    default: return '🔔'
  }
})

const randomFrom = (arr) => arr[Math.floor(Math.random() * arr.length)]
const randomType = () => {
  const types = ['flirty', 'motivational', 'serious', 'funny', 'casual', 'spicy', 'genz']
  return types[Math.floor(Math.random() * types.length)]
}

/* SOUND */
const playBeep = () => {
  try {
    const Ctx = window.AudioContext || window.webkitAudioContext
    const ctx = new Ctx()
    const osc = ctx.createOscillator()
    const gain = ctx.createGain()
    osc.type = 'sine'
    osc.frequency.value = 880
    gain.gain.setValueAtTime(0.0001, ctx.currentTime)
    gain.gain.exponentialRampToValueAtTime(0.15, ctx.currentTime + 0.01)
    osc.connect(gain)
    gain.connect(ctx.destination)
    osc.start()
    setTimeout(() => {
      gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 0.02)
      osc.stop(ctx.currentTime + 0.03)
      setTimeout(() => ctx.close().catch(() => {}), 50)
    }, 250)
  } catch { /* ignore */ }
}

const playNotificationSound = () => {
  try {
    const audio = new Audio('/notification.mp3')
    audio.play().catch(() => {
      playBeep()
    })
  } catch {
    playBeep()
  }
}

const showRandomNotification = (preferredType, messageOverride) => {
  const type = preferredType && notificationMessages[preferredType]
    ? preferredType
    : randomType()

  const message = messageOverride || randomFrom(notificationMessages[type])

  notification.value = {
    visible: true,
    type,
    message
  }

  if (hideNotificationTimeout.value) {
    clearTimeout(hideNotificationTimeout.value)
  }
  hideNotificationTimeout.value = setTimeout(() => {
    notification.value.visible = false
  }, 4000)

  playNotificationSound()
}

/* AUTH HANDLER */
const handleSubmit = () => {
  if (!email.value || !password.value) {
    alert('Please enter email and password 🙂')
    return
  }

  if (mode.value === 'signup') {
    if (!name.value) {
      alert('Please enter your name for signup 🙂')
      return
    }
    if (password.value !== confirmPassword.value) {
      alert('Passwords do not match 😅')
      return
    }
    showRandomNotification('flirty')
  } else {
    showRandomNotification('motivational')
  }

  screen.value = 'dashboard'
}

/* SUBJECT HELPERS */
const getPriorityColor = (priority) => {
  if (priority === 'High') return 'bg-red-500/20 text-red-200 border border-red-400/60'
  if (priority === 'Low') return 'bg-emerald-500/20 text-emerald-100 border border-emerald-400/60'
  if (priority === 'Just tracking') return 'bg-slate-500/20 text-slate-100 border border-slate-400/60'
  return 'bg-amber-500/20 text-amber-100 border border-amber-400/60'
}

/* LOAD FROM BACKEND */
const loadFromBackend = async () => {
  try {
    const [subRes, sesRes] = await Promise.all([
      fetch(`${API_BASE}/subjects`),
      fetch(`${API_BASE}/sessions`)
    ])

    const subs = await subRes.json()
    const sess = await sesRes.json()

    subjects.value = subs.map(s => ({
      ...s,
      tagColor: getPriorityColor(s.priority || 'Medium')
    }))

    upcomingSessions.value = sess

    console.log('Loaded from backend ✅', {
      subjects: subjects.value,
      sessions: upcomingSessions.value
    })
  } catch (err) {
    console.error('Failed to load from backend ❌', err)
    showRandomNotification('serious', 'Could not reach backend, using empty data.')
  }
}

/* ADD SUBJECT (backend) */
const addSubject = async () => {
  if (!newSubjectName.value.trim()) {
    alert('Please enter a subject name 🙂')
    return
  }

  const body = {
    name: newSubjectName.value.trim(),
    priority: newSubjectPriority.value,
    description: newSubjectDescription.value.trim(),
    chaptersLeft: newSubjectChapters.value ?? null,
    nextSession: newSubjectNextSession.value.trim()
  }

  try {
    const res = await fetch(`${API_BASE}/subjects`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    })

    if (!res.ok) {
      throw new Error('Failed to create subject')
    }

    const saved = await res.json()

    subjects.value.push({
      ...saved,
      tagColor: getPriorityColor(saved.priority || 'Medium')
    })

    showRandomNotification('casual', 'New subject added and saved ✅')
  } catch (err) {
    console.error('Error creating subject', err)
    alert('Error while saving subject to backend 😢')
  }

  newSubjectName.value = ''
  newSubjectPriority.value = 'Medium'
  newSubjectDescription.value = ''
  newSubjectChapters.value = null
  newSubjectNextSession.value = ''
}

/* DELETE SUBJECT (backend) */
const deleteSubject = async (id) => {
  try {
    const res = await fetch(`${API_BASE}/subjects/${id}`, {
      method: 'DELETE'
    })

    if (!res.ok && res.status !== 204) {
      throw new Error('Failed to delete subject')
    }

    subjects.value = subjects.value.filter(s => s.id !== id)
    showRandomNotification('serious', 'Subject removed. Only the real ones stay 📚')
  } catch (err) {
    console.error('Error deleting subject', err)
    alert('Error while deleting subject from backend 😢')
  }
}

/* ADD SESSION (backend) */
const addSession = async () => {
  if (!newSessionSubject.value || !newSessionTopic.value || !newSessionDate.value || !newSessionTime.value) {
    alert('Please fill subject, topic, date and time 🙂')
    return
  }

  const datetimeString = `${newSessionDate.value}T${newSessionTime.value}:00`

  const body = {
    subject: newSessionSubject.value,
    topic: newSessionTopic.value,
    date: newSessionDate.value,
    time: newSessionTime.value,
    duration: newSessionDuration.value || 30,
    datetime: datetimeString,
    notified: false
  }

  try {
    const res = await fetch(`${API_BASE}/sessions`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    })

    if (!res.ok) {
      throw new Error('Failed to create session')
    }

    const saved = await res.json()
    upcomingSessions.value.push(saved)

    showRandomNotification('spicy', 'Session saved. I’ll ping you when it’s time 😈')
  } catch (err) {
    console.error('Error creating session', err)
    alert('Error while saving session to backend 😢')
  }

  newSessionSubject.value = ''
  newSessionTopic.value = ''
  newSessionDate.value = ''
  newSessionTime.value = ''
  newSessionDuration.value = 60
}

/* DELETE SESSION (backend) */
const deleteSession = async (id) => {
  try {
    const res = await fetch(`${API_BASE}/sessions/${id}`, {
      method: 'DELETE'
    })

    if (!res.ok && res.status !== 204) {
      throw new Error('Failed to delete session')
    }

    upcomingSessions.value = upcomingSessions.value.filter(s => s.id !== id)
    showRandomNotification('funny', 'Ok that session just got yeeted from the schedule 😂')
  } catch (err) {
    console.error('Error deleting session', err)
    alert('Error while deleting session from backend 😢')
  }
}

/* SCHEDULER */
let schedulerInterval = null

const checkUpcomingSessions = () => {
  const now = new Date()
  upcomingSessions.value.forEach((session) => {
    if (session.notified || !session.datetime) return
    const target = new Date(session.datetime)
    if (isNaN(target.getTime())) return
    if (now >= target) {
      session.notified = true
      showRandomNotification(
        'motivational',
        `Time for ${session.subject} – ${session.topic}. Let’s lock in 📚`
      )
    }
  })
}

/* TASKS */
const onTaskToggle = (task) => {
  if (task.completed) {
    showRandomNotification('genz')
  }
}

/* LOCALSTORAGE (optional backup; still keeps) */
const STORAGE_KEY = 'sss-frontend-data'

const saveToStorage = () => {
  try {
    const data = {
      subjects: subjects.value,
      sessions: upcomingSessions.value,
      tasks: todayTasks.value
    }
    localStorage.setItem(STORAGE_KEY, JSON.stringify(data))
  } catch {
    // ignore
  }
}

/* LIFECYCLE */
onMounted(() => {
  loadFromBackend()
  schedulerInterval = setInterval(checkUpcomingSessions, 15000)
})

onBeforeUnmount(() => {
  if (schedulerInterval) clearInterval(schedulerInterval)
})

watch([subjects, upcomingSessions, todayTasks], saveToStorage, { deep: true })

/* LOGOUT */
const logout = () => {
  screen.value = 'auth'
}
</script>
