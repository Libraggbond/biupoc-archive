---
title: 'amtt-hiboss-language-sqli: 安美数字酒店宽带运营系统SQL注入漏洞'
cve: ''
severity: 高危
type: ''
vendor: ''
product: 安美数字酒店宽带运营系统
published: '2025-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/evOa_fWj1fk-OgY0dsIuw52WxEXZEy6ncT4g7rGGvimioNRXBiFXTF4Oo7QK_HbY-Od-hLkd9Z_PtneY4H0mYsJk6COaE4-3tBaS98HXacCyT2vb3Lyo_O0t7mIcYHpGwF0BQcdjAv9r
references:
- https://github.com/zan8in/pocwiki/blob/main/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9FSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9F/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Flist_qry.php%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-39121
- https://stack.chaitin.com/poc/detail/4057
- https://ddpoc.com/DVB-2025-10278.html
- https://mrxn.net/jswz/amttgroup-user-get_ip-vlanid-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9F/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fget_ip.phpSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/amttgroup-get_user_enrollment-userid-sqli.html
- https://www.ddpoc.com/DVB-2024-6543.html
- https://github.com/jinghu11/Kpanda-vulnerability/blob/main/A18-1%E5%AE%89%E7%BE%8E-%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9F-SQL.pdf
- https://mrxn.net/jswz/amttgroup-user-list_qry-UserID-sqli.html
- https://www.ddpoc.com/DVB-2023-4886.html
- https://cn-sec.com/archives/2137141.html
- https://github.com/adminlove520/vulnerability/blob/main/A18-2%E5%AE%89%E7%BE%8E-%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9F-SQL.pdf
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9F/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fget_user_enrollment.php%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/SleepingBag945/dddd/releases
- https://www.sentinelone.com/vulnerability-database/cve-2025-13123/
- https://www.sentinelone.com/vulnerability-database/cve-2025-12253/
- https://vuldb.com/vuln/247340
- https://cn-sec.com/archives/2148336.html
---

# amtt-hiboss-language-sqli: 安美数字酒店宽带运营系统SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/evOa_fWj1fk-OgY0dsIuw52WxEXZEy6ncT4g7rGGvimioNRXBiFXTF4Oo7QK_HbY-Od-hLkd9Z_PtneY4H0mYsJk6COaE4-3tBaS98HXacCyT2vb3Lyo_O0t7mIcYHpGwF0BQcdjAv9r) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：安美数字酒店宽带运营系统
- **收录日期**：2025-09-01
- **PoC 状态**：Not yet public

## 描述

fofa: title=酒店宽带运营系统zoomeye: app:"安美数字酒店宽带运营系统"

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/pocwiki/blob/main/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9FSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9F/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Flist_qry.php%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-39121
- https://stack.chaitin.com/poc/detail/4057
- https://ddpoc.com/DVB-2025-10278.html
- https://mrxn.net/jswz/amttgroup-user-get_ip-vlanid-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9F/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fget_ip.phpSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/amttgroup-get_user_enrollment-userid-sqli.html
- https://www.ddpoc.com/DVB-2024-6543.html
- https://github.com/jinghu11/Kpanda-vulnerability/blob/main/A18-1%E5%AE%89%E7%BE%8E-%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9F-SQL.pdf
- https://mrxn.net/jswz/amttgroup-user-list_qry-UserID-sqli.html
- https://www.ddpoc.com/DVB-2023-4886.html
- https://cn-sec.com/archives/2137141.html
- https://github.com/adminlove520/vulnerability/blob/main/A18-2%E5%AE%89%E7%BE%8E-%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9F-SQL.pdf
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9F/%E5%AE%89%E7%BE%8E%E6%95%B0%E5%AD%97%E9%85%92%E5%BA%97%E5%AE%BD%E5%B8%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fget_user_enrollment.php%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/SleepingBag945/dddd/releases
- https://www.sentinelone.com/vulnerability-database/cve-2025-13123/
- https://www.sentinelone.com/vulnerability-database/cve-2025-12253/
- https://vuldb.com/vuln/247340
- https://cn-sec.com/archives/2148336.html
