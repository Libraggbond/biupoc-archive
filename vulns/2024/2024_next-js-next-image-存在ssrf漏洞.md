---
title: Next.js /_next/image 存在SSRF漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造
vendor: ''
product: Next.js
published: '2024-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kTu1AzP93gq5nWwJPdjW2txDvoNj9Jaj9JmtSv-ENgSv5KTdrlzqyrnpjbkSD02JGe_tmUaKmyansy30tw
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11236
---

# Next.js /_next/image 存在SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kTu1AzP93gq5nWwJPdjW2txDvoNj9Jaj9JmtSv-ENgSv5KTdrlzqyrnpjbkSD02JGe_tmUaKmyansy30tw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造
- **影响产品**：Next.js
- **收录日期**：2024-05-15
- **PoC 状态**：Not yet public

## 描述

Next.js /_next/image 存在SSRF漏洞，在受影响版本中，当使用Server Actions服务端试图执行基于相对路径的重定向时，如果 Host 头被篡改，会错误地将重定向的基地址设置为攻击者指定的地址进行请求，可能导致内网信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11236
