def deduplicate(records):
    out={}
    for r in records:
        platform=(r.get('platform') or '').lower()
        identity=r.get('creator_id') or (r.get('profile_url') or r.get('account') or r.get('masked_nickname') or '').strip().lower().rstrip('/')
        key=(platform,identity) if identity else (platform,'unknown',len(out))
        if key not in out:
            out[key]=dict(r); out[key]['content_tags']=list(dict.fromkeys(r.get('content_tags') or []))
        else:
            x=out[key]
            x['content_tags']=list(dict.fromkeys((x.get('content_tags') or [])+(r.get('content_tags') or [])))
            for field in ('followers','avg_views_recent_10','engagement_rate_ratio','country','language','profile_url','account'):
                if x.get(field) in (None,'') and r.get(field) not in (None,''): x[field]=r[field]
    return list(out.values())
