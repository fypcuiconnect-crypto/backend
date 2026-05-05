const ACCESS = 'comsats_admin_access_token'
const REFRESH = 'comsats_admin_refresh_token'
const ADMIN = 'comsats_admin_profile'

export function setAdminSession({ access_token, refresh_token, admin }) {
  if (access_token) localStorage.setItem(ACCESS, access_token)
  if (refresh_token) localStorage.setItem(REFRESH, refresh_token)
  if (admin) localStorage.setItem(ADMIN, JSON.stringify(admin))
}

export function getAdminAccessToken() {
  return localStorage.getItem(ACCESS)
}

export function getAdminRefreshToken() {
  return localStorage.getItem(REFRESH)
}

export function getStoredAdmin() {
  try {
    const raw = localStorage.getItem(ADMIN)
    return raw ? JSON.parse(raw) : null
  } catch {
    return null
  }
}

export function clearAdminSession() {
  localStorage.removeItem(ACCESS)
  localStorage.removeItem(REFRESH)
  localStorage.removeItem(ADMIN)
}
