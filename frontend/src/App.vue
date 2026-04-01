<template>
  <div class="wrapper">
    <div class="card">

      <div class="right">
        <div class="branding-content">
          <p class="welcome">WELCOME TO</p>
          <h2 class="brand">AIDOTIO</h2>
          <div class="line"></div>
          <p class="subtitle">Login to Access Dashboard</p>
        </div>
      </div>

      <div class="left">
        <h1 class="title">{{ isRegister ? 'Register' : 'Sign In' }}</h1>

        <div class="role">
          <button type="button" @click="formData.role='user'" :class="{ active: formData.role === 'user' }">User</button>
          <button type="button" @click="formData.role='admin'" :class="{ active: formData.role === 'admin' }">Admin</button>
        </div>

        <form @submit.prevent="handleSubmit">
          
          <div v-if="isRegister">
            <div class="row">
              <label>NAME</label>
              <input v-model="formData.name" placeholder="Your Full Name" required />
            </div>

            <div class="row">
              <label>PHONE</label>
              <input v-model="formData.phone" placeholder="Enter Phone Number" required />
            </div>
          </div>

          <div class="row">
            <label>{{ isRegister ? 'EMAIL' : 'EMAIL / PHONE' }}</label>
            <input v-model="formData.identifier" placeholder="example@gmail.com" required />
          </div>

          <div class="row">
            <label>PASSWORD</label>
            <div class="password-wrapper">
              <input :type="showPassword ? 'text' : 'password'" v-model="formData.password" placeholder="••••••••" required />
              <span class="toggle-pass" @click="showPassword = !showPassword">
                {{ showPassword ? 'Hide' : 'Show' }}
              </span>
            </div>
          </div>

          <button type="submit" class="btn" :disabled="loading">
            {{ loading ? 'Processing...' : (isRegister ? 'REGISTER' : 'LOGIN') }}
          </button>
        </form>

        <p class="switch">
          {{ isRegister ? 'Already have an account?' : 'New user?' }}
          <span @click="isRegister = !isRegister">
            {{ isRegister ? 'Login' : 'Register' }}
          </span>
        </p>

        <p v-if="message" :class="['msg', { error: message.includes('Error') || message.includes('failed') }]">
          {{ message }}
        </p>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const isRegister = ref(false)
const showPassword = ref(false)
const loading = ref(false)
const message = ref('')

const formData = ref({
  name: '',
  phone: '',
  identifier: '',
  password: '',
  role: 'user'
})

const handleSubmit = async () => {
  loading.value = true
  message.value = ''

  const endpoint = isRegister.value ? '/api/register' : '/api/login'
  const payload = {
    ...formData.value,
    email: formData.value.identifier,
    phone: isRegister.value ? formData.value.phone : formData.value.identifier
  }

  try {
    const res = await axios.post(`http://127.0.0.1:5000${endpoint}`, payload)
    message.value = res.data.message
    if (res.data.status === 'success' && isRegister.value) isRegister.value = false
  } catch (err) {
    message.value = err.response?.data?.message || 'Connection Error'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;900&display=swap');

* {
  font-family: 'Inter', sans-serif;
  box-sizing: border-box;
}

.wrapper {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: #f0f2f5;
  padding: 20px;
}

.card {
  width: 100%;
  max-width: 1050px;
  display: flex;
  border-radius: 24px;
  overflow: hidden;
  background: white;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.12);
}

/* RIGHT BRANDING PANEL */
.right {
  flex: 1;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 40px;
  text-align: center;
}

.welcome { font-size: 11px; letter-spacing: 3px; opacity: 0.8; text-transform: uppercase; }
.brand { font-size: 48px; font-weight: 900; margin: 8px 0; letter-spacing: -1px; }
.line { width: 50px; height: 4px; background: white; margin: 10px auto; border-radius: 10px; }
.subtitle { font-size: 16px; opacity: 0.9; }

/* LEFT FORM PANEL */
.left {
  flex: 1.2;
  padding: 60px;
  background: #ffffff;
}

.title { font-size: 32px; font-weight: 800; margin-bottom: 10px; color: #1a202c; letter-spacing: -0.5px; }

.role {
  display: flex;
  margin: 30px 0;
  background: #f1f5f9;
  padding: 5px;
  border-radius: 14px;
}

.role button {
  flex: 1;
  padding: 12px;
  border: none;
  background: transparent;
  cursor: pointer;
  font-weight: 700;
  color: #64748b;
  border-radius: 10px;
  transition: all 0.3s ease;
}

.role .active {
  background: white;
  color: #3b82f6;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

/* INPUT ROWS - TOP LEFT HEADINGS */
.row {
  display: flex;
  flex-direction: column;
  margin-bottom: 20px;
}

.row label {
  font-size: 11px;
  font-weight: 800;
  color: #475569;
  margin-bottom: 8px;
  letter-spacing: 0.8px;
  text-align: left; /* Align labels left */
}

.row input {
  width: 100%;
  padding: 15px 18px;
  border-radius: 12px;
  border: 1.5px solid #e2e8f0;
  background: #ffffff; /* White text boxes */
  color: #0f172a; /* Black input text */
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s, box-shadow 0.2s;
}

.row input:focus {
  border-color: #3b82f6;
  box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.1);
}

/* PASSWORD STYLING FIX */
.password-wrapper {
  position: relative;
  width: 100%;
}

.toggle-pass {
  position: absolute;
  right: 15px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 12px;
  cursor: pointer;
  color: #3b82f6;
  font-weight: 700;
}

/* BUTTONS & LINKS */
.btn {
  width: 100%;
  margin-top: 15px;
  padding: 16px;
  border: none;
  border-radius: 14px;
  background: linear-gradient(90deg, #3b82f6, #8b5cf6);
  color: white;
  font-weight: 800;
  font-size: 15px;
  cursor: pointer;
  transition: transform 0.2s, opacity 0.2s;
}

.btn:hover { opacity: 0.95; }
.btn:active { transform: scale(0.98); }
.btn:disabled { opacity: 0.6; cursor: not-allowed; }

.switch { margin-top: 25px; font-size: 14px; text-align: center; color: #64748b; }
.switch span { color: #3b82f6; cursor: pointer; font-weight: 700; margin-left: 5px; }

.msg { margin-top: 20px; font-size: 14px; text-align: center; color: #10b981; font-weight: 700; }
.msg.error { color: #ef4444; }

/* RESPONSIVE DESIGN */
@media (max-width: 768px) {
  .wrapper { padding: 10px; }
  
  .card {
    flex-direction: column;
    max-width: 450px;
    height: auto;
  }

  .right {
    order: 1; /* Moves branding to the top */
    padding: 60px 20px;
  }

  .left {
    order: 2; /* Form sits below branding */
    padding: 40px 25px;
  }

  .brand { font-size: 38px; }
  .title { font-size: 28px; text-align: center; }
  .role { margin: 20px 0; }
}
</style>