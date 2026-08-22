import { useEffect, useState } from 'react'
import { useNavigate, useParams } from 'react-router-dom'
import LeadForm from '../components/LeadForm'
import { api } from '../services/api'
export default function LeadFormPage(){const {id}=useParams(),nav=useNavigate(),[lead,setLead]=useState(),[error,setError]=useState(''),[saving,setSaving]=useState(false);useEffect(()=>{if(id)api.lead(id).then(setLead).catch(e=>setError(e.message))},[id]);const save=async values=>{setSaving(true);try{const saved=await api.save(values,id);nav(`/leads/${saved.id}`,{state:{notice:id?'Lead updated.':'Lead created.'}})}catch(e){setError(e.message)}finally{setSaving(false)}};if(id&&!lead&&!error)return <p>Loading lead…</p>;return <><header><div><p className="eyebrow">{id?'UPDATE':'NEW'}</p><h1>{id?'Edit lead':'Add lead'}</h1></div></header>{error&&<p className="error">{error}</p>}<LeadForm initial={lead} onSave={save} saving={saving}/></>}

