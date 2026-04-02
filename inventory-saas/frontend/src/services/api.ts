import axios from 'axios'

export const api = axios.create({
  baseURL: (import.meta as any).env.VITE_API_URL + '/api'
})

export async function listTenants() {
  const { data } = await api.get('/tenants')
  return data
}

export async function createTenant(name: string) {
  const { data } = await api.post('/tenants', { name })
  return data
}

export async function uploadExcel(tenantId: string, file: File) {
  const form = new FormData()
  form.append('file', file)
  const { data } = await api.post(`/imports/excel?tenant_id=${encodeURIComponent(tenantId)}`, form, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
  return data
}

export async function calculate(importId: string) {
  const { data } = await api.post(`/imports/${importId}/calculate`, {})
  return data
}

export async function getResults(importId: string) {
  const { data } = await api.get(`/imports/${importId}/results`)
  return data
}
