const ACCESS = 'comsats_access_token'
const REFRESH = 'comsats_refresh_token'
const USER = 'comsats_user'

export function setSession({ access_token, refresh_token, user }) {
  if (access_token) localStorage.setItem(ACCESS, access_token)
  if (refresh_token) localStorage.setItem(REFRESH, refresh_token)
  if (user) localStorage.setItem(USER, JSON.stringify(user))
}

export function getAccessToken() {
  return localStorage.getItem(ACCESS)
}

export function getRefreshToken() {
  return localStorage.getItem(REFRESH)
}

export function getStoredUser() {
  try {
    const raw = localStorage.getItem(USER)
    return raw ? JSON.parse(raw) : null
  } catch {
    return null
  }
}

export function clearSession() {
  localStorage.removeItem(ACCESS)
  localStorage.removeItem(REFRESH)
  localStorage.removeItem(USER)
}

/** Merge into stored user without touching tokens */
export function patchStoredUser(updates) {
  const u = getStoredUser()
  if (!u) return
  localStorage.setItem(USER, JSON.stringify({ ...u, ...updates }))
}
