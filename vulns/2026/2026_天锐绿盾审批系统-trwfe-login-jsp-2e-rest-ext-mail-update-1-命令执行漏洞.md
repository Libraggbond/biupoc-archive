---
title: 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/rest/ext/mail/update/1 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2026-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8fz5jKLbPJHCVVycxwMyNLVj8f93QWpdeLgLGy-U3SC2JazqKf8b-wr67ht8SCQt2U4puGcs5ABi4MGVA4T_Tr3NZ0V-Apmr4X743cv_sxBa8qlADqBqsXg_q8IfnHuZCdtAi4kR6pcQGul5CT_0QALIqw
references:
- https://mrxn.net/jswz/trwfe-update-rce.html
- https://mrxn.net/jswz/trwfe-template-rce.html
- https://mrxn.net/jswz/trwfe-mergeQuery-rce.html
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
- https://mrxn.net/jswz/trwfe-findRolePage-sqli.html
- https://mrxn.net/jswz/trwfe-findUserTrustees-rce.html
- https://mrxn.net/jswz/trwfe-importDate-rce.html
- https://www.gm7.org/archives/30547
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
- https://cn-sec.com/archives/3127703.html
---

# 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/rest/ext/mail/update/1 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8fz5jKLbPJHCVVycxwMyNLVj8f93QWpdeLgLGy-U3SC2JazqKf8b-wr67ht8SCQt2U4puGcs5ABi4MGVA4T_Tr3NZ0V-Apmr4X743cv_sxBa8qlADqBqsXg_q8IfnHuZCdtAi4kR6pcQGul5CT_0QALIqw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2026-01-16
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统的 /ext/mail/update/{mailId} 接口存在 Fastjson 反序列化漏洞，该接口在处理用户提交的 JSON 数据时未进行有效的安全校验，攻击者可构造恶意 JSON 数据利用 Fastjson 反序列化缺陷，在未经授权的情况下触发服务器执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-update-rce.html
- https://mrxn.net/jswz/trwfe-template-rce.html
- https://mrxn.net/jswz/trwfe-mergeQuery-rce.html
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
- https://mrxn.net/jswz/trwfe-findRolePage-sqli.html
- https://mrxn.net/jswz/trwfe-findUserTrustees-rce.html
- https://mrxn.net/jswz/trwfe-importDate-rce.html
- https://www.gm7.org/archives/30547
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
- https://cn-sec.com/archives/3127703.html
