import { apiAdminJson, apiAdminUpload } from './adminHttp'
import { apiJson } from './http'

export function adminLogin(email, password) {
  return apiJson('/admin/login', {
    method: 'POST',
    body: JSON.stringify({ email, password }),
    auth: false,
  })
}

export function listUsersAdmin(page = 1, page_size = 20) {
  const q = new URLSearchParams({ page: String(page), page_size: String(page_size) })
  return apiAdminJson(`/admin/users?${q}`, { auth: true })
}

export function deleteUserAdmin(userId) {
  return apiAdminJson(`/admin/users/${encodeURIComponent(userId)}`, {
    method: 'DELETE',
    auth: true,
  })
}

export function getKbStatus() {
  return apiAdminJson('/admin/knowledge-base/status', { auth: true })
}

/** Merge one CSV into FAISS via admin endpoint (uses FormData factory for refresh retry). */
export function mergeKbCsvUpload(formDataFactory) {
  return apiAdminUpload('/admin/knowledge-base/upload', formDataFactory, { auth: true })
}
