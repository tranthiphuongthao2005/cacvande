const $ = id => document.getElementById(id);
const escape = value => String(value ?? '—').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const badge = value => `<span class="badge ${escape(value)}">${escape(value)}</span>`;
const date = value => value ? new Date(value).toLocaleString('vi-VN', {timeZone:'Asia/Saigon'}) : '—';
const bullets = values => values?.length ? `<ul>${values.map(v=>`<li>${escape(v)}</li>`).join('')}</ul>` : '<p class="muted">Chưa có dữ liệu</p>';
let page = 1;
async function get(url, options) {
  const response = await fetch(url, options);
  if (response.status === 401) {
    $('login').hidden = false; $('list').hidden = true; $('detail').hidden = true; $('logout').hidden = true;
    throw Error('Vui lòng đăng nhập bằng mật khẩu dashboard.');
  }
  const data = await response.json();
  if (!response.ok) throw Error(typeof data.detail === 'string' ? data.detail : 'Yêu cầu không hợp lệ. Kiểm tra bộ lọc.');
  $('login').hidden = true; $('logout').hidden = false;
  return data;
}
async function showList() {
  const params = new URLSearchParams({page, page_size:10});
  for (let [key, value] of new FormData($('filters'))) {
    if (value && ['since','until'].includes(key)) value = new Date(value).toISOString();
    if (value) params.set(key, value);
  }
  const data = await get('/incidents?' + params);
  $('list').hidden = false; $('detail').hidden = true;
  $('count').textContent = `${data.total} sự cố khớp bộ lọc`;
  $('rows').innerHTML = data.items.length ? data.items.map(i => `<tr><td>${escape(date(i.created_at))}</td><td><span class="mono">${escape(i.trace_id)}</span><small class="mono">${escape(i.incident_id)}</small></td><td>${escape(i.services.join(' · ') || i.selected_service)}<small>${escape(i.analysis_mode)}</small></td><td>${badge(i.analysis_status)}</td><td>${badge(i.context_completeness || 'UNKNOWN')}</td><td><a href="#incident=${encodeURIComponent(i.incident_id)}">Chi tiết →</a></td></tr>`).join('') : '<tr><td colspan="6">Chưa có sự cố khớp bộ lọc.</td></tr>';
  $('page').textContent = `Trang ${page} / ${Math.max(1,Math.ceil(data.total/10))}`;
  $('prev').disabled = page <= 1; $('next').disabled = page * 10 >= data.total;
}
async function showDetail(id) {
  const data = await get('/dashboard/incidents/' + encodeURIComponent(id));
  const i = data.incident, r = i.report || {}, events = data.context?.events || [];
  const eventIds = new Set(events.map(e=>e.event_id));
  const evidenceLinks = ids => (ids || []).map(eventId => eventIds.has(eventId)
    ? `<a class="mono" href="#incident=${encodeURIComponent(i.incident_id)}&event=${escape(eventId)}">${escape(eventId)}</a>`
    : `<span class="mono">${escape(eventId)} (snapshot chưa có)</span>`).join(' ');
  const hypotheses = (r.hypotheses || []).map(claim =>
    `<li><p>${escape(claim.text)}</p><div class="evidence">${evidenceLinks(claim.event_ids)}</div></li>`).join('');
  const failure = i.analysis_error_code
    ? `<p role="status">Mã lỗi phân tích · <strong>${escape(i.analysis_error_code)}</strong>. Xem trạng thái kiểm chứng và snapshot bên dưới.</p>`
    : '';
  $('list').hidden = true; $('detail').hidden = false;
  $('detail').innerHTML = `<a class="back" href="#">← Danh sách sự cố</a><div class="panel"><div class="list-title"><h2>Chi tiết sự cố</h2>${badge(i.analysis_status)}</div><p class="mono">Incident ${escape(i.incident_id)}<br>Trace ${escape(i.trace_id)}</p><p class="muted">${escape(date(i.created_at))} · ${escape(i.analysis_mode)} · ${escape(i.provider_type)} / ${escape(i.model_name)}</p></div>
  ${failure}
  <div class="cards"><div class="panel"><span>ĐỘ ĐẦY ĐỦ DỮ LIỆU</span>${badge(i.context_completeness || 'UNKNOWN')}</div><div class="panel"><span>THỜI GIAN XỬ LÝ</span><strong>${escape(i.processing_time_ms)} ms</strong></div><div class="panel"><span>REPLAY ĐƯỢC GHI NHẬN</span><strong>${data.replay_count === null ? 'Chưa có dữ liệu' : escape(data.replay_count)}</strong></div><div class="panel"><span>THÔNG BÁO</span><strong>${escape(i.notification_status)}</strong></div></div>
  <div class="grid"><div class="panel"><h2>Phân tích nguyên nhân</h2><p>${escape(r.suspected_root_cause?.text || 'Chưa có kết luận nguyên nhân từ báo cáo này.')}</p><h3>Giới hạn của kết quả</h3>${bullets(r.limitations)}<h3>Kiểm tra tiếp theo</h3>${bullets(r.recommended_checks)}</div><div class="panel"><h2>Kiểm chứng bằng chứng</h2><p class="mono">${escape(i.evidence_validation_status)}</p>${bullets(r.validation_warnings)}<p>Yêu cầu review · <strong>${i.review_required ? 'Có' : 'Chưa ghi nhận'}</strong></p><p class="muted">Replay gần nhất · ${escape(date(data.last_replayed_at))}</p><p class="muted">Các replay trước khi bật dashboard chưa có lịch sử đầy đủ.</p></div></div>
  <div class="panel analysis-details"><h2>Giả thuyết và thông tin còn thiếu</h2>
    <p>Service nghi ngờ · <strong>${escape(r.suspected_root_cause_service || 'Chưa xác định')}</strong></p>
    <p>Service bị ảnh hưởng theo quan sát · ${escape((r.affected_services || []).join(' · ') || 'Chưa xác định')}</p>
    <h3>Bằng chứng cho nhận định nguyên nhân</h3><div class="evidence">${evidenceLinks(r.suspected_root_cause?.event_ids) || '<p class="muted">Chưa có nhận định nguyên nhân.</p>'}</div>
    <h3>Giả thuyết cần kiểm tra</h3>${hypotheses ? `<ul>${hypotheses}</ul>` : '<p class="muted">Báo cáo chưa có giả thuyết bổ sung.</p>'}
    <h3>Thông tin còn thiếu</h3>${bullets(r.missing_information)}
    <h3>Đề xuất xử lý có điều kiện</h3>${bullets(r.suggested_remediations)}
    <p class="muted">Prompt ${escape(i.prompt_version)} · Input tokens ${escape(i.token_usage?.input_tokens)} · Output tokens ${escape(i.token_usage?.output_tokens)}</p>
  </div>
  <div class="panel evidence"><h2>Sự kiện bằng chứng</h2>${evidenceLinks(r.evidence_event_ids) || '<p class="muted">Báo cáo chưa có bằng chứng.</p>'}</div>
  <div class="panel table-wrap"><div class="timeline-title"><h2>Timeline theo trace</h2><p class="muted">${data.context ? 'Snapshot đã lưu lúc lấy context phân tích · thời gian Asia/Saigon · thứ tự tăng dần' : 'Incident cũ chưa lưu snapshot. Các quan sát đã lưu trong báo cáo được hiển thị bên dưới.'}</p></div><table><thead><tr><th>Thời điểm</th><th>Service</th><th>Sự kiện</th><th>HTTP</th><th>Event ID</th></tr></thead><tbody>${events.length ? [...events].sort((a,b)=>a.timestamp.localeCompare(b.timestamp)||a.event_id.localeCompare(b.event_id)).map(e=>`<tr class="event" id="event-${escape(e.event_id)}"><td>${escape(date(e.timestamp))}</td><td>${escape(e.service_name)}</td><td>${escape(e.message)}<small>${escape(e.error_type || e.dependency_service || '')}</small></td><td>${escape(e.status_code)}</td><td class="mono">${escape(e.event_id)}</td></tr>`).join('') : (r.observations || []).map(o=>`<tr><td>—</td><td>${escape(o.service_name)}</td><td>${escape(o.kind)}</td><td>${escape(o.value)}</td><td class="mono">${escape(o.event_id)}</td></tr>`).join('') || '<tr><td colspan="5">Chưa có sự kiện để hiển thị.</td></tr>'}</tbody></table></div>`;
}
async function render() {
  $('message').textContent = '';
  try {
    const params = new URLSearchParams(location.hash.slice(1));
    if (params.get('incident')) {
      await showDetail(params.get('incident'));
      document.querySelectorAll('.event.selected').forEach(row=>row.classList.remove('selected'));
      const row = document.getElementById('event-' + params.get('event'));
      if (row) { row.classList.add('selected'); row.scrollIntoView({block:'center'}); }
    } else await showList();
  } catch (error) { $('message').textContent = error.message; }
}
$('login').addEventListener('submit', async event => {
  event.preventDefault();
  try { await get('/dashboard/login', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({password:$('password').value})}); $('password').value = ''; await render(); }
  catch(error) { $('message').textContent = error.message; }
});
$('logout').addEventListener('click', async()=>{await fetch('/dashboard/logout',{method:'POST'}); await render();});
$('filters').addEventListener('submit', event=>{event.preventDefault();page=1;render();});
$('filters').addEventListener('reset', ()=>{page=1;setTimeout(render,0);});
$('prev').addEventListener('click',()=>{page--;render();});
$('next').addEventListener('click',()=>{page++;render();});
window.addEventListener('hashchange',render);
render();
