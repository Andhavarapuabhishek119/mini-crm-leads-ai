const BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api'
const request = async (path, options = {}) => {
  const token = localStorage.getItem('crm_token')
  const response = await fetch(`${BASE}${path}`, { ...options, headers: { 'Content-Type': 'application/json', ...(token ? { Authorization: `Token ${token}` } : {}), ...options.headers } })
  const body = await response.json().catch(() => ({}))
  if (!response.ok) throw new Error(body.detail || body.error || Object.values(body)[0]?.[0] || 'Request failed.')
  return body
}
export const api = {
  login: (username, password) => request('/auth/login/', { method: 'POST', body: JSON.stringify({ username, password }) }),
  leads: (params = {}) => request(`/leads/?${new URLSearchParams(params)}`),
  lead: id => request(`/leads/${id}/`),
  save: (lead, id) => request(`/leads/${id ? `${id}/` : ''}`, { method: id ? 'PATCH' : 'POST', body: JSON.stringify(lead) }),
  remove: id => request(`/leads/${id}/`, { method: 'DELETE' }),
  insight: id => request(`/leads/${id}/ai-summary/`, { method: 'POST' }),
}

