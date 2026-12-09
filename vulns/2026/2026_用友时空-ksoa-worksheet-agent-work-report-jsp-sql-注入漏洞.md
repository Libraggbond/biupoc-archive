---
title: 用友时空-KSOA /worksheet/agent_work_report.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: ''
published: '2026-08-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4_QNL0VYljO4NYhmeOG7VYa76qmaYhBLEOphxBGWR7iJK8cMmbfvuUEGHlHCEANaRFeXEgopPMfds4dKrHI3Osr2HRWNBhKVElXnewgGKMwAEX9fLhHwsmKnzw
references:
- https://gobysec.net/updates#
---

# 用友时空-KSOA /worksheet/agent_work_report.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4_QNL0VYljO4NYhmeOG7VYa76qmaYhBLEOphxBGWR7iJK8cMmbfvuUEGHlHCEANaRFeXEgopPMfds4dKrHI3Osr2HRWNBhKVElXnewgGKMwAEX9fLhHwsmKnzw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **收录日期**：2026-08-31
- **PoC 状态**：Not yet public

## 描述

用友时空-KSOA系统的agent_work_report.jsp页面存在SQL时间盲注漏洞，攻击者可通过构造恶意id参数注入SQL语句，利用WAITFOR DELAY实现时间延迟，获取数据库敏感信息，进一步可能导致系统被入侵控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
