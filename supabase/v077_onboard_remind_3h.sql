-- v0.77 註冊未完成提醒信：從 24 小時後提早到 3 小時後寄（多數人停在建立檔案，24 小時後早就忘了）
create or replace function private.onboard_remind_run()
returns int language plpgsql security definer set search_path = public, private, extensions as $$
declare
  cfg private.mail_config%rowtype; k text; n int := 0; r record; html text; subj text; stage text;
begin
  select * into cfg from private.mail_config where id = 1;
  if not coalesce(cfg.enabled, false) then return 0; end if;
  select decrypted_secret into k from vault.decrypted_secrets where name = 'resend_api_key' limit 1;
  if k is null then return 0; end if;

  for r in
    select p.id, u.email, (u.phone_confirmed_at is not null and nullif(u.phone,'') is not null) as phone_ok
      from profiles p join auth.users u on u.id = p.id
     where p.status = 'incomplete' and not coalesce(p.is_admin, false)
       and u.email is not null and u.email <> '' and u.email_confirmed_at is not null
       and p.created_at < now() - interval '3 hours'
       and p.created_at > now() - interval '7 days'
       and not exists (select 1 from private.onboard_reminders o where o.user_id = p.id)
     order by p.created_at
     limit 50
  loop
    if r.phone_ok then
      stage := 'profile';
      subj := '你的微糖檔案只差一步';
      html := '你已經完成手機驗證了，只差建立檔案就能送審。<br>只要填暱稱、身分、年齡、所在地和一張頭像，<br>大約 2 分鐘；自我介紹可以上架後再慢慢寫。';
    else
      stage := 'phone';
      subj := '完成手機驗證，就能開始認識微糖的會員';
      html := '你的微糖帳號已經建立好了，下一步是手機驗證。<br>手機只用來確認你是真人、一人一個帳號，<br>號碼不會顯示給任何會員。';
    end if;
    html := private.mail_wrap(case stage when 'profile' then '只差一步' else '完成手機驗證' end, html,
      '繼續完成註冊', 'https://onethirdsugar.com/#/onboarding',
      '開站期間所有功能免費。<br>這是唯一一封提醒信，之後不會再寄；<br>如果不是你註冊的，忽略這封信即可。');
    perform net.http_post(
      url := 'https://api.resend.com/emails',
      headers := jsonb_build_object('Authorization', 'Bearer ' || k, 'Content-Type', 'application/json'),
      body := jsonb_build_object('from', cfg.from_email, 'to', jsonb_build_array(r.email), 'subject', subj, 'html', html, 'reply_to', 'support@onethirdsugar.com'));
    insert into private.onboard_reminders (user_id, stage) values (r.id, stage);
    n := n + 1;
  end loop;
  return n;
end $$;
revoke execute on function private.onboard_remind_run() from public, anon, authenticated;
