import { useState } from 'react'
const empty = { name:'', company:'', email:'', phone:'', source:'website', status:'new', notes:'' }
export default function LeadForm({ initial, onSave, saving }) {
  const [values, setValues] = useState(initial || empty); const [error, setError] = useState('')
  const update = e => setValues({ ...values, [e.target.name]: e.target.value })
  const submit = async e => { e.preventDefault(); if (!values.name.trim() || !values.email.trim()) return setError('Name and email are required.'); setError(''); await onSave(values) }
  return <form onSubmit={submit} className="form">{error && <p className="error">{error}</p>}
    <label>Name<input name="name" value={values.name} onChange={update} required /></label><label>Company<input name="company" value={values.company} onChange={update} /></label>
    <label>Email<input name="email" type="email" value={values.email} onChange={update} required /></label><label>Phone<input name="phone" value={values.phone} onChange={update} /></label>
    <label>Source<select name="source" value={values.source} onChange={update}>{['website','referral','cold_call'].map(x=><option key={x}>{x}</option>)}</select></label>
    <label>Status<select name="status" value={values.status} onChange={update}>{['new','contacted','qualified','won','lost'].map(x=><option key={x}>{x}</option>)}</select></label>
    <label className="wide">Notes<textarea name="notes" value={values.notes} onChange={update} rows="5" /></label><button disabled={saving}>{saving ? 'Saving…' : 'Save lead'}</button>
  </form>
}

