MIN_FOLLOWERS=10000
MIN_AVG_VIEWS=8000
VALID_PLATFORMS={'youtube','tiktok','instagram'}
def tier_for(n):
    if n is None: return None
    if n>=1000000: return 'Tier 1'
    if n>=100000: return 'Tier 2'
    if n>=10000: return 'Tier 3'
    return None
def qualify_record(r):
    p=(r.get('platform') or '').lower(); f=r.get('followers'); a=r.get('avg_views_recent_10')
    tags=r.get('content_tags') or []; dates=r.get('recent_content_dates') or []
    if p not in VALID_PLATFORMS:
        r['qualification_status']='Needs Review'; r['notes']='Unsupported/missing platform.'; return r
    if f is not None and f<MIN_FOLLOWERS:
        r['qualification_status']='Rejected'; r['notes']='Followers below 10,000.'; return r
    if a is not None and a<MIN_AVG_VIEWS:
        r['qualification_status']='Rejected'; r['notes']='Latest-10 average below universal 8,000 threshold.'; return r
    missing=[]
    if f is None: missing.append('Follower count missing.')
    if a is None: missing.append('Latest-10 average missing.')
    if not tags: missing.append('Recent tag evidence missing.')
    if not dates: missing.append('Recent publication date evidence missing.')
    if missing:
        r['qualification_status']='Needs Review'; r['notes']=' '.join(missing)
    else:
        r['qualification_status']='Qualified'; r['tier']=tier_for(f); r.setdefault('notes','')
    return r
