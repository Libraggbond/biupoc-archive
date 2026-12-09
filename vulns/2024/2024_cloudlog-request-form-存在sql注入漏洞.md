---
title: Cloudlog request_form 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: magicbug
product: Cloudlog
published: '2024-12-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Vv9mT-HBUzopr0IOJVBq-8Io6PzPwKdXEPIKnZmusv03L5_6kgaPyynq9Z8GqEfykoLbw4Mchnx49m_1yrQqzt1LUXlZbg
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9Frequest_form%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.tutusec.com/734.html
- https://www.ddpoc.com/DVB-2024-8602.html
- https://avd.aliyun.com/detail?id=AVD-2024-48259
- https://cve.imfht.com/detail/CVE-2024-48259
- https://chiggerlor.substack.com/p/unauthenticated-sql-injection-in-9a3
- https://pentest-tools.com/vulnerabilities-exploits/cloudlog-sql-injection_29290
- https://nvd.nist.gov/vuln/detail/CVE-2024-48259
- https://github.com/advisories/GHSA-99cw-3x24-r8wh
- https://www.ddpoc.com/DVB-2024-8320.html
---

# Cloudlog request_form 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vv9mT-HBUzopr0IOJVBq-8Io6PzPwKdXEPIKnZmusv03L5_6kgaPyynq9Z8GqEfykoLbw4Mchnx49m_1yrQqzt1LUXlZbg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Cloudlog
- **收录日期**：2024-12-16
- **PoC 状态**：Not yet public

## 描述

Cloudlog 是一个自托管的 PHP应用程序，可让您在任何地方记录您的业余无线电联系人。使用PHP和MySQL构建的基于Web的业余无线电记录应用程序支持从HF到微波的一般站记录任务.Cloudlog存在前台未授权SQL注入漏洞攻击者可获取数据库敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9Frequest_form%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.tutusec.com/734.html
- https://www.ddpoc.com/DVB-2024-8602.html
- https://avd.aliyun.com/detail?id=AVD-2024-48259
- https://cve.imfht.com/detail/CVE-2024-48259
- https://chiggerlor.substack.com/p/unauthenticated-sql-injection-in-9a3
- https://pentest-tools.com/vulnerabilities-exploits/cloudlog-sql-injection_29290
- https://nvd.nist.gov/vuln/detail/CVE-2024-48259
- https://github.com/advisories/GHSA-99cw-3x24-r8wh
- https://www.ddpoc.com/DVB-2024-8320.html
