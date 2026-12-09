---
title: D-Security终端文件保护系统 /DLP/public/admintool/system_setting/sys_ds_logfile_displaylog.jsp 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: D-Security
published: '2025-01-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Q7XirDHBlgcflh0XSic0oJIKSXdhkj8L_757qpvln-gDM7ZY3-6jBqk3wLhCy3DDwJ7WKrTb07W2ii6jWxZ8_lJanZrc_GsEa4k0jCTaKay6cLJhp0pqeMemqpmFiIX22WXjVJwwwVQ2Q_M7Vld9jX0MahNpcmt4OE9Y-XlWcQMSxEb3P0L463rCd90
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/WNJsoft/W%26Jsoft-D-Security%E6%95%B0%E6%8D%AE%E4%BB%BF%E6%B3%84%E9%9C%B2%E7%B3%BB%E7%BB%9F(DLP)%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8683.html
- https://blog.csdn.net/user_hs/article/details/145125336
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://www.6cloudtech.com/portal/article/index/id/1464.html
---

# D-Security终端文件保护系统 /DLP/public/admintool/system_setting/sys_ds_logfile_displaylog.jsp 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q7XirDHBlgcflh0XSic0oJIKSXdhkj8L_757qpvln-gDM7ZY3-6jBqk3wLhCy3DDwJ7WKrTb07W2ii6jWxZ8_lJanZrc_GsEa4k0jCTaKay6cLJhp0pqeMemqpmFiIX22WXjVJwwwVQ2Q_M7Vld9jX0MahNpcmt4OE9Y-XlWcQMSxEb3P0L463rCd90) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：D-Security
- **收录日期**：2025-01-10
- **PoC 状态**：Not yet public

## 描述

D-Security终端文件保护系统是一款专注于企业文件管理效率与安全的解决方案。该系统对文件进行全文加密，降低了被破解的风险，并被政府和国安局等情报单位认定为安全文件加密产品。系统的 /DLP/public/admintool/system_setting/sys_ds_logfile_displaylog.jsp 接口存在文件读取漏洞，攻击者可以通过构造恶意请求读取系统中的任意文件（如数据库配置文件、系统配置文件等），可能导致敏感信息泄露，进一步危害系统安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/WNJsoft/W%26Jsoft-D-Security%E6%95%B0%E6%8D%AE%E4%BB%BF%E6%B3%84%E9%9C%B2%E7%B3%BB%E7%BB%9F(DLP)%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8683.html
- https://blog.csdn.net/user_hs/article/details/145125336
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://www.6cloudtech.com/portal/article/index/id/1464.html
