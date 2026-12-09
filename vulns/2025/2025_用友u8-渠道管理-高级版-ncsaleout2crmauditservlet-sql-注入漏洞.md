---
title: 用友U8 渠道管理(高级版) /NCSaleOut2CRMAuditServlet SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ao8z3_icVVdpVC3rxlwlQNZ1grXmybrSzRqp_qOiTenmb25uP-KAJsHFrMG7PZYpnidmfp4wwUrv-pJeal513mI8AiUpD2s3ikpd17mCeccT2nL8tv0hrM2Q664aX9JKneCrBmLT6Q
references:
- https://mrxn.net/jswz/yonyou-business-test-imgdo-sqli.html
- http://chanjet.net/news.asp?id=59877
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-06298
- https://www.ufida168.com/case_detail/5022.html
- https://mrxn.net/jswz/yonyou-api-gettoken_new-sqli.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-03986
- https://www.ddpoc.com/DVB-2025-9853.html
- https://cn-sec.com/archives/5067361.html
- https://www.ufida168.com/case_detail/4492.html
---

# 用友U8 渠道管理(高级版) /NCSaleOut2CRMAuditServlet SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ao8z3_icVVdpVC3rxlwlQNZ1grXmybrSzRqp_qOiTenmb25uP-KAJsHFrMG7PZYpnidmfp4wwUrv-pJeal513mI8AiUpD2s3ikpd17mCeccT2nL8tv0hrM2Q664aX9JKneCrBmLT6Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

用友U8 渠道管理(高级版)存在SQL注入漏洞，攻击者可以通过向/NCSaleOut2CRMAuditServlet接口发送特制的请求，利用SQL注入漏洞获取数据库信息，可能导致敏感数据泄露或数据库被篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-business-test-imgdo-sqli.html
- http://chanjet.net/news.asp?id=59877
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-06298
- https://www.ufida168.com/case_detail/5022.html
- https://mrxn.net/jswz/yonyou-api-gettoken_new-sqli.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-03986
- https://www.ddpoc.com/DVB-2025-9853.html
- https://cn-sec.com/archives/5067361.html
- https://www.ufida168.com/case_detail/4492.html
