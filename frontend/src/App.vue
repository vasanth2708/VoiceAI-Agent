<template>
  <div class="h-screen bg-[#f7f7f8] flex flex-col">
    <!-- Login Screen -->
    <div v-if="!isAuthenticated" class="flex-1 flex items-center justify-center p-4">
      <div class="w-full max-w-sm">
        <div class="text-center mb-6">
          <h1 class="text-3xl font-semibold text-gray-900 mb-1">
            Voice Agent
          </h1>
          <p class="text-gray-600 text-sm">AI-Powered Voice Assistant</p>
        </div>

        <div class="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
          <div class="mb-6">
            <div class="flex gap-1 mb-4 bg-gray-100 rounded-lg p-1">
              <button
                @click="showLogin = true"
                class="flex-1 py-2 rounded-md font-medium text-sm transition-all"
                :class="showLogin ? 'bg-white text-gray-900 shadow-sm' : 'text-gray-600'"
              >
                Login
              </button>
              <button
                @click="showLogin = false"
                class="flex-1 py-2 rounded-md font-medium text-sm transition-all"
                :class="!showLogin ? 'bg-white text-gray-900 shadow-sm' : 'text-gray-600'"
              >
                Register
              </button>
            </div>

            <form @submit.prevent="showLogin ? handleLogin() : handleRegister()">
              <div class="space-y-3">
                <div>
                  <label class="block text-gray-700 text-xs font-medium mb-1">Username</label>
                  <input
                    v-model="username"
                    type="text"
                    required
                    class="w-full px-3 py-2 rounded-lg bg-white border border-gray-300 text-gray-900 text-sm placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-[#10a37f] focus:border-transparent"
                    placeholder="Enter username"
                  />
                </div>
                <div>
                  <label class="block text-gray-700 text-xs font-medium mb-1">Password</label>
                  <input
                    v-model="password"
                    type="password"
                    required
                    class="w-full px-3 py-2 rounded-lg bg-white border border-gray-300 text-gray-900 text-sm placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-[#10a37f] focus:border-transparent"
                    placeholder="Enter password"
                  />
                </div>
              </div>

              <button
                type="submit"
                class="w-full mt-4 py-2.5 bg-[#10a37f] text-white rounded-lg font-medium text-sm hover:bg-[#0d9171] transition-all"
              >
                {{ showLogin ? 'Login' : 'Register' }}
              </button>
            </form>

            <p v-if="authError" class="mt-3 text-red-500 text-xs text-center">{{ authError }}</p>
            <p v-if="authSuccess" class="mt-3 text-green-600 text-xs text-center">{{ authSuccess }}</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Main Chat Interface -->
    <div v-else class="flex-1 flex flex-col h-screen">
      <!-- Header -->
      <div class="bg-white border-b border-gray-200 px-4 py-3 flex-shrink-0">
        <div class="max-w-5xl mx-auto flex items-center justify-between">
          <div class="flex items-center gap-2">
            <h1 class="text-lg font-semibold text-gray-900">Voice Agent</h1>
            <span class="text-sm text-gray-500">• {{ currentUsername }}</span>
          </div>
          <button
            @click="handleLogout"
            class="px-3 py-1.5 text-sm text-gray-600 hover:text-gray-900 hover:bg-gray-100 rounded-lg transition-all flex items-center gap-1.5"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
            </svg>
            Logout
          </button>
        </div>
      </div>

      <!-- Main Chat Area -->
      <div class="flex-1 overflow-hidden bg-white">
        <div class="h-full max-w-5xl mx-auto flex flex-col">
          <!-- Chat Area -->
          <div class="flex-1 overflow-y-auto px-4 py-4 space-y-4" ref="chatContainer">
          <div v-if="messages.length === 0" class="h-full flex items-center justify-center">
            <div class="text-center text-gray-400">
              <div class="text-4xl mb-3">💬</div>
              <p class="text-sm">Click the microphone to start</p>
              <p class="text-xs mt-1 text-gray-400">Dynamic voice detection enabled</p>
            </div>
          </div>

          <div v-for="(message, index) in messages" :key="index" 
               class="flex gap-3" 
               :class="message.type === 'user' ? 'justify-end' : 'justify-start'">
            <div v-if="message.type === 'assistant'" class="flex-shrink-0">
              <div class="w-7 h-7 rounded-sm bg-[#10a37f] flex items-center justify-center text-white text-xs font-semibold">
                AI
              </div>
            </div>
            
            <div class="max-w-[80%]">
              <div class="rounded-lg px-3 py-2"
                   :class="message.type === 'user' 
                     ? 'bg-gray-100 text-gray-900' 
                     : 'bg-white text-gray-900'">
                <p class="text-sm leading-relaxed">{{ message.text }}</p>
              </div>
              <span class="text-xs text-gray-400 mt-1 block" 
                    :class="message.type === 'user' ? 'text-right' : ''">{{ message.time }}</span>
            </div>

            <div v-if="message.type === 'user'" class="flex-shrink-0">
              <div class="w-7 h-7 rounded-sm bg-gray-900 flex items-center justify-center text-white text-xs">
                👤
              </div>
            </div>
          </div>

          <!-- Loading indicator -->
          <div v-if="isProcessing" class="flex gap-3 justify-start">
            <div class="flex-shrink-0">
              <div class="w-7 h-7 rounded-sm bg-[#10a37f] flex items-center justify-center text-white text-xs font-semibold">
                AI
              </div>
            </div>
            <div class="bg-white rounded-lg px-3 py-2">
              <div class="flex gap-1">
                <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 0ms"></div>
                <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 150ms"></div>
                <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 300ms"></div>
              </div>
            </div>
          </div>
        </div>

          <!-- Controls -->
          <div class="border-t border-gray-200 bg-white px-4 py-3 flex-shrink-0">
            <div class="flex items-center gap-3">
              <!-- Record Button -->
              <button
                @click="toggleRecording"
                :disabled="isProcessing"
                class="relative flex-shrink-0"
              >
                <div class="w-10 h-10 rounded-lg flex items-center justify-center transition-all"
                     :class="isRecording 
                       ? 'bg-red-500 hover:bg-red-600' 
                       : 'bg-[#10a37f] hover:bg-[#0d9171]'">
                  <svg v-if="!isRecording" class="w-5 h-5 text-white" fill="currentColor" viewBox="0 0 20 20">
                    <path fill-rule="evenodd" d="M7 4a3 3 0 016 0v4a3 3 0 11-6 0V4zm4 10.93A7.001 7.001 0 0017 8a1 1 0 10-2 0A5 5 0 015 8a1 1 0 00-2 0 7.001 7.001 0 006 6.93V17H6a1 1 0 100 2h8a1 1 0 100-2h-3v-2.07z" clip-rule="evenodd" />
                  </svg>
                  <div v-else class="w-3 h-3 bg-white rounded-sm"></div>
                </div>
              </button>

              <!-- Status & Visualizer -->
              <div class="flex-1 flex items-center gap-2">
                <div class="flex items-center gap-1.5 min-w-[100px]">
                  <div class="w-1.5 h-1.5 rounded-full" 
                       :class="isRecording ? 'bg-red-500 animate-pulse' : 'bg-green-500'"></div>
                  <span class="text-xs text-gray-600">{{ statusText }}</span>
                </div>
                
                <!-- Audio Visualizer -->
                <div class="flex-1 flex items-center gap-0.5 h-8 max-w-md">
                  <div v-for="i in 30" :key="i" 
                       class="flex-1 rounded-full transition-all duration-150"
                       :class="isRecording ? 'bg-[#10a37f]/40' : 'bg-gray-200'"
                       :style="{ 
                         height: isRecording ? `${getBarHeight(i)}%` : '20%',
                       }">
                  </div>
                </div>
              </div>

              <!-- Clear Button -->
              <button
                @click="clearConversation"
                class="px-3 py-2 bg-gray-100 hover:bg-gray-200 text-gray-700 text-sm rounded-lg transition-all flex items-center gap-1.5"
              >
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                </svg>
                Clear
              </button>
            </div>

            <!-- Info Text -->
            <div class="mt-2 text-center">
              <p v-if="!isRecording" class="text-xs text-gray-500">Click mic to record • Auto-stops when silent</p>
              <p v-else class="text-xs text-red-500 font-medium">🔴 Recording...</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Footer -->
      <div class="bg-white border-t border-gray-100 py-2 flex-shrink-0">
        <p class="text-xs text-gray-400 text-center">Powered by Faster-Whisper • AWS Bedrock • AWS Polly</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, nextTick } from 'vue'
import axios from 'axios'

// Auth state
const isAuthenticated = ref(false)
const showLogin = ref(true)
const username = ref('')
const password = ref('')
const authToken = ref('')
const currentUsername = ref('')
const authError = ref('')
const authSuccess = ref('')

// Chat state
const messages = ref([])
const isRecording = ref(false)
const isProcessing = ref(false)
const statusText = ref('Ready')
const sessionId = ref('')
const chatContainer = ref(null)

// Recording state
let mediaRecorder = null
let audioChunks = []
let audioContext = null
let analyser = null
let animationId = null
let silenceTimeout = null
let recordingStartTime = null

const barHeights = ref(Array(30).fill(0))

// Voice Activity Detection
const SILENCE_THRESHOLD = 30 // Audio level threshold
const SILENCE_DURATION = 2000 // 2 seconds of silence to stop
const MIN_RECORDING_TIME = 1000 // Minimum 1 second recording
const MAX_RECORDING_TIME = 30000 // Maximum 30 seconds

const getBarHeight = (index) => {
  return barHeights.value[index] || 20
}

const scrollToBottom = async () => {
  await nextTick()
  if (chatContainer.value) {
    chatContainer.value.scrollTop = chatContainer.value.scrollHeight
  }
}

const addMessage = (text, type) => {
  const now = new Date()
  messages.value.push({
    text,
    type,
    time: now.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' })
  })
  scrollToBottom()
}

// Auth functions
const handleLogin = async () => {
  authError.value = ''
  authSuccess.value = ''
  
  try {
    const res = await axios.post('/api/login', {
      username: username.value,
      password: password.value
    })
    
    if (res.data.success) {
      authToken.value = res.data.token
      currentUsername.value = res.data.username
      isAuthenticated.value = true
      localStorage.setItem('authToken', authToken.value)
      localStorage.setItem('username', currentUsername.value)
      
      // Create a new session
      await createSession()
    } else {
      authError.value = res.data.error || 'Login failed'
    }
  } catch (error) {
    authError.value = error.response?.data?.error || 'Login failed'
  }
}

const handleRegister = async () => {
  authError.value = ''
  authSuccess.value = ''
  
  try {
    const res = await axios.post('/api/register', {
      username: username.value,
      password: password.value
    })
    
    if (res.data.success) {
      authSuccess.value = 'Registration successful! Please login.'
      showLogin.value = true
      password.value = ''
    } else {
      authError.value = res.data.error || 'Registration failed'
    }
  } catch (error) {
    authError.value = error.response?.data?.error || 'Registration failed'
  }
}

const handleLogout = async () => {
  try {
    await axios.post('/api/logout', {}, {
      headers: { Authorization: `Bearer ${authToken.value}` }
    })
  } catch (error) {
    console.error('Logout error:', error)
  }
  
  authToken.value = ''
  currentUsername.value = ''
  isAuthenticated.value = false
  messages.value = []
  sessionId.value = ''
  localStorage.removeItem('authToken')
  localStorage.removeItem('username')
  username.value = ''
  password.value = ''
}

const createSession = async () => {
  try {
    const res = await axios.post('/api/session/create', {}, {
      headers: { Authorization: `Bearer ${authToken.value}` }
    })
    
    if (res.data.success) {
      sessionId.value = res.data.session_id
    }
  } catch (error) {
    console.error('Session creation error:', error)
  }
}

// Dynamic voice detection
const checkVoiceActivity = () => {
  if (!analyser || !isRecording.value) return

  const dataArray = new Uint8Array(analyser.frequencyBinCount)
  analyser.getByteFrequencyData(dataArray)

  // Calculate average volume
  const average = dataArray.reduce((a, b) => a + b) / dataArray.length

  // Update visualizer
  const barCount = 30
  const step = Math.floor(dataArray.length / barCount)

  for (let i = 0; i < barCount; i++) {
    const value = dataArray[i * step]
    barHeights.value[i] = 20 + (value / 255) * 80
  }

  // Voice activity detection
  const currentTime = Date.now()
  const recordingDuration = currentTime - recordingStartTime

  if (average > SILENCE_THRESHOLD) {
    // Voice detected - clear silence timeout
    if (silenceTimeout) {
      clearTimeout(silenceTimeout)
      silenceTimeout = null
    }
  } else {
    // Silence detected
    if (!silenceTimeout && recordingDuration > MIN_RECORDING_TIME) {
      // Start silence countdown
      silenceTimeout = setTimeout(() => {
        if (isRecording.value) {
          console.log('Stopping due to silence')
          stopRecording()
        }
      }, SILENCE_DURATION)
    }
  }

  // Max recording time check
  if (recordingDuration > MAX_RECORDING_TIME) {
    console.log('Stopping due to max time')
    stopRecording()
    return
  }

  animationId = requestAnimationFrame(checkVoiceActivity)
}

const toggleRecording = async () => {
  if (isRecording.value) {
    stopRecording()
  } else {
    await startRecording()
  }
}

const startRecording = async () => {
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
    
    // Setup audio context for visualization and VAD
    audioContext = new AudioContext()
    analyser = audioContext.createAnalyser()
    const source = audioContext.createMediaStreamSource(stream)
    source.connect(analyser)
    analyser.fftSize = 256

    mediaRecorder = new MediaRecorder(stream)
    audioChunks = []
    recordingStartTime = Date.now()

    mediaRecorder.ondataavailable = (event) => {
      audioChunks.push(event.data)
    }

    mediaRecorder.onstop = async () => {
      const audioBlob = new Blob(audioChunks, { type: 'audio/wav' })
      await processAudio(audioBlob)
      
      stream.getTracks().forEach(track => track.stop())
      if (audioContext) {
        audioContext.close()
      }
      if (animationId) {
        cancelAnimationFrame(animationId)
      }
      if (silenceTimeout) {
        clearTimeout(silenceTimeout)
        silenceTimeout = null
      }
      barHeights.value = Array(30).fill(0)
    }

    mediaRecorder.start()
    isRecording.value = true
    statusText.value = 'Recording...'
    
    checkVoiceActivity()

  } catch (error) {
    console.error('Error accessing microphone:', error)
    statusText.value = 'Microphone access denied'
  }
}

const stopRecording = () => {
  if (mediaRecorder && mediaRecorder.state !== 'inactive') {
    mediaRecorder.stop()
    isRecording.value = false
    statusText.value = 'Processing...'
  }
}

const processAudio = async (audioBlob) => {
  isProcessing.value = true

  try {
    // Convert to base64
    const reader = new FileReader()
    reader.readAsArrayBuffer(audioBlob)
    
    reader.onloadend = async () => {
      const arrayBuffer = reader.result
      
      // Convert to PCM 16-bit
      const audioContext = new AudioContext({ sampleRate: 16000 })
      const audioBuffer = await audioContext.decodeAudioData(arrayBuffer.slice(0))
      const pcmData = audioBuffer.getChannelData(0)
      const int16Array = new Int16Array(pcmData.length)
      
      for (let i = 0; i < pcmData.length; i++) {
        int16Array[i] = Math.max(-32768, Math.min(32767, pcmData[i] * 32768))
      }
      
      const base64Audio = btoa(String.fromCharCode(...new Uint8Array(int16Array.buffer)))

      // Transcribe
      statusText.value = 'Transcribing...'
      const transcribeRes = await axios.post('/api/transcribe', {
        audio_data: base64Audio,
        session_id: sessionId.value
      }, {
        headers: { Authorization: `Bearer ${authToken.value}` }
      })

      const userText = transcribeRes.data.text

      if (!userText || userText.length < 3) {
        statusText.value = 'No speech detected'
        isProcessing.value = false
        setTimeout(() => {
          statusText.value = 'Ready'
        }, 2000)
        return
      }

      addMessage(userText, 'user')

      // Generate response
      statusText.value = 'Thinking...'
      const generateRes = await axios.post('/api/generate', {
        text: userText,
        session_id: sessionId.value
      }, {
        headers: { Authorization: `Bearer ${authToken.value}` }
      })

      const aiResponse = generateRes.data.response
      addMessage(aiResponse, 'assistant')

      // Text to speech
      statusText.value = 'Speaking...'
      const speakRes = await axios.post('/api/speak', {
        text: aiResponse,
        session_id: sessionId.value
      }, {
        responseType: 'blob',
        headers: { Authorization: `Bearer ${authToken.value}` }
      })

      const audioUrl = URL.createObjectURL(speakRes.data)
      const audio = new Audio(audioUrl)
      
      audio.onended = () => {
        statusText.value = 'Ready'
        isProcessing.value = false
      }
      
      audio.play()
    }
  } catch (error) {
    console.error('Error processing audio:', error)
    statusText.value = 'Error occurred'
    isProcessing.value = false
    setTimeout(() => {
      statusText.value = 'Ready'
    }, 2000)
  }
}

const clearConversation = async () => {
  messages.value = []
  // Create new session
  await createSession()
  statusText.value = 'New conversation started'
  setTimeout(() => {
    statusText.value = 'Ready'
  }, 1500)
}

// Check for existing auth on mount
onMounted(() => {
  const token = localStorage.getItem('authToken')
  const user = localStorage.getItem('username')
  
  if (token && user) {
    authToken.value = token
    currentUsername.value = user
    isAuthenticated.value = true
    createSession()
  }
})

onUnmounted(() => {
  if (animationId) {
    cancelAnimationFrame(animationId)
  }
  if (silenceTimeout) {
    clearTimeout(silenceTimeout)
  }
  if (audioContext) {
    audioContext.close()
  }
})
</script>
