import { Link } from 'react-router-dom'
export default function LeadTable({ leads, onDelete }) {
  if (!leads.length) return <p className="empty">No leads found.</p>
  return <div className="table-wrap"><table><thead><tr><th>Name</th><th>Company</th><th>Email</th><th>Phone</th><th>Source</th><th>Status</th><th>Created</th><th>Actions</th></tr></thead><tbody>{leads.map(lead=><tr key={lead.id}><td>{lead.name}</td><td>{lead.company || '—'}</td><td>{lead.email}</td><td>{lead.phone || '—'}</td><td><span className="badge">{lead.source}</span></td><td><span className={`badge ${lead.status}`}>{lead.status}</span></td><td>{new Date(lead.created_at).toLocaleDateString()}</td><td className="actions"><Link to={`/leads/${lead.id}`}>View</Link><Link to={`/leads/${lead.id}/edit`}>Edit</Link><button className="link danger" onClick={()=>onDelete(lead)}>Delete</button></td></tr>)}</tbody></table></div>
}

