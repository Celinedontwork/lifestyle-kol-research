import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from validate_data import qualify_record,tier_for
def test_universal_8000_rejects_beauty():
 r={'platform':'youtube','followers':12000,'avg_views_recent_10':7999,'content_tags':['beauty'],'recent_content_dates':['2026-12-01']}
 assert qualify_record(r)['qualification_status']=='Rejected'
def test_beauty_8000_qualifies():
 r={'platform':'tiktok','followers':12000,'avg_views_recent_10':8000,'content_tags':['beauty'],'recent_content_dates':['2026-12-01']}
 assert qualify_record(r)['qualification_status']=='Qualified'
def test_other_tag_same_threshold():
 r={'platform':'instagram','followers':12000,'avg_views_recent_10':8000,'content_tags':['daily_vlog'],'recent_content_dates':['2026-12-01']}
 assert qualify_record(r)['qualification_status']=='Qualified'
def test_tier_edges():
 assert tier_for(1000000)=='Tier 1' and tier_for(100000)=='Tier 2' and tier_for(10000)=='Tier 3' and tier_for(9999) is None
