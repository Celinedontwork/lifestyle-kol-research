from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
from openpyxl.utils import get_column_letter
COLS=['序号','平台','Tier','creator_id','账号','主页链接','粉丝量','互动率(%)','地区','语言','平均播放_近10条','邮箱','备注','内容标签','数据更新时间']
def export_excel(records,path,run_at=None):
    wb=Workbook(); ws=wb.active; ws.title='Qualified Creators'; ws.append(COLS)
    good=[r for r in records if r.get('qualification_status')=='Qualified']
    for i,r in enumerate(good,1):
        ratio=r.get('engagement_rate_ratio')
        ws.append([i,r.get('platform'),r.get('tier'),r.get('creator_id'),r.get('account'),r.get('profile_url'),r.get('followers'),ratio*100 if ratio is not None else None,r.get('country'),r.get('language'),r.get('avg_views_recent_10'),r.get('email_address'),r.get('notes'),', '.join(r.get('content_tags') or []),r.get('data_updated_at') or run_at])
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='355070')
    ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
    for i,w in enumerate([8,14,12,24,24,40,14,14,16,14,20,32,40,28,24],1): ws.column_dimensions[get_column_letter(i)].width=w
    if any(r.get('qualification_status')=='Needs Review' for r in records):
        rv=wb.create_sheet('Needs Review'); rv.append(['平台','creator_id','账号/掩码昵称','粉丝量','平均播放_近10条','地区','语言','内容标签','备注'])
        for r in records:
            if r.get('qualification_status')=='Needs Review':
                rv.append([r.get('platform'),r.get('creator_id'),r.get('account') or r.get('masked_nickname'),r.get('followers'),r.get('avg_views_recent_10'),r.get('country'),r.get('language'),', '.join(r.get('content_tags') or []),r.get('notes')])
        for c in rv[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='6C757D')
        rv.freeze_panes='A2'; rv.auto_filter.ref=rv.dimensions
    Path(path).parent.mkdir(parents=True,exist_ok=True); wb.save(path)
