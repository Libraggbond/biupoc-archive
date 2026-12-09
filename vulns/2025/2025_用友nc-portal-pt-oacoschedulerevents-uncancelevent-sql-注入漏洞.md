---
title: 用友NC /portal/pt/oacoSchedulerEvents/uncancelEvent SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: 用友NC
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SH5JZsBDcF00v9Bi6gWe-UTVUf63bDLhvsvRd5iKHayxiQ1OOD6GThC7D2Jw3wnOzTMCXoylkyIX0FpaxsizL-0zhXpLlLs6xmqdYhlYFcyBecPg1QXOTz1J3Zc
references:
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-uncancelEvent-sqli.html
- https://www.gm7.org/archives/12638
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-oacoSchedulerEvents%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
- https://www.secevery.com/toBugInfo?id=1800764622542905345
- https://cn-sec.com/archives/2842812.html
- https://cn-sec.com/archives/2844897.html
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-isAgentLimit-agent-sqli.html
- https://www.cnblogs.com/0day-li/p/19007070
---

# 用友NC /portal/pt/oacoSchedulerEvents/uncancelEvent SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SH5JZsBDcF00v9Bi6gWe-UTVUf63bDLhvsvRd5iKHayxiQ1OOD6GThC7D2Jw3wnOzTMCXoylkyIX0FpaxsizL-0zhXpLlLs6xmqdYhlYFcyBecPg1QXOTz1J3Zc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友NC
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

用友NC系统 /portal/pt/oacoSchedulerEvents/uncancelEvent接口 存在SQL注入漏洞 ，攻击者可通过构造恶意SQL语句进行注入攻击。利用该漏洞，攻击者可以获取敏感数据库信息（如管理员密码、用户个人信息），在高权限场景下甚至可以向服务器写入木马程序，进一步获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-uncancelEvent-sqli.html
- https://www.gm7.org/archives/12638
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-oacoSchedulerEvents%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
- https://www.secevery.com/toBugInfo?id=1800764622542905345
- https://cn-sec.com/archives/2842812.html
- https://cn-sec.com/archives/2844897.html
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-isAgentLimit-agent-sqli.html
- https://www.cnblogs.com/0day-li/p/19007070
