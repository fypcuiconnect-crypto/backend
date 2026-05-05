import { Navigate, useLocation } from 'react-router-dom'
import { getAdminAccessToken } from './adminStorage'

export default function RequireAdminAuth({ children }) {
  const location = useLocation()
  const token = getAdminAccessToken()
  if (!token) {
    return <Navigate to="/admin/login" replace state={{ from: location.pathname }} />
  }
  return children
}
