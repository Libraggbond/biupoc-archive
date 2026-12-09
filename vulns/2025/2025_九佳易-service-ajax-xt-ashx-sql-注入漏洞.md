---
title: 九佳易 /Service/Ajax_XT.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: ''
product: 九佳易
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NfvniT_DwFcs4HqCA6MDLs2xVztcnDBjIOKcPv67SMczGegXolv2AdU8HQ3xsqjFM61IDg-WndvE02Dq8eeJiST-bqa3W_EY00mg
references:
- https://mrxn.net/jswz/a8erp-Ajax_XT-sqli.html
- http://zone.ci/secarticles/wx/510803.html
- https://cn-sec.com/archives/5050754.html
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://mrxn.net/tag/SQL%E6%B3%A8%E5%85%A5
- https://github.com/Sec-Fork/POC-20250106
---

# 九佳易 /Service/Ajax_XT.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NfvniT_DwFcs4HqCA6MDLs2xVztcnDBjIOKcPv67SMczGegXolv2AdU8HQ3xsqjFM61IDg-WndvE02Dq8eeJiST-bqa3W_EY00mg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：九佳易
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

九佳易系统管理系统中的&nbsp;Ajax_XT.ashx&nbsp;通用处理程序接口存在 SQL 注入漏洞，该接口主要用于处理前端 AJAX 请求并与后端数据库进行交互。由于接口未对客户端传入的关键参数进行严格的输入校验、参数化处理或特殊字符转义，攻击者可通过构造恶意的 SQL 语句片段注入到请求参数中，使后端数据库执行非授权的 SQL 操作，进而窃取、篡改甚至销毁数据库中的敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/a8erp-Ajax_XT-sqli.html
- http://zone.ci/secarticles/wx/510803.html
- https://cn-sec.com/archives/5050754.html
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://mrxn.net/tag/SQL%E6%B3%A8%E5%85%A5
- https://github.com/Sec-Fork/POC-20250106
