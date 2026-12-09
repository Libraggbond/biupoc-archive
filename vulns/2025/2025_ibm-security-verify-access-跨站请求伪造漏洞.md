---
title: IBM Security Verify Access 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: ''
product: IBM Security Verify Access
published: '2025-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GZN-HMtxUMbI2R3cGn1AlrM06MpJ-RKas4pr2YLTrFYlhGTqSS7Vts7OeIu6Du_DmeucE6Y1W5qt1lZYnztlUcZ3pti2HDEO41uFccBU
references:
- https://www.cnvd.org.cn/patchInfo/show/674456
- https://cve.circl.lu/vuln/cnvd-2025-06212
- https://www.ibm.com/support/pages/security-bulletin-security-vulnerabilities-have-been-found-ibm-verify-identity-access-and-ibm-security-verify-access-2
- https://cve.circl.lu/vuln/CVE-2024-35138
- https://www.cve.org/CVERecord?id=CVE-2024-35138
- https://devhub.checkmarx.com/cve-details/cve-2024-35138/
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-2431
- https://www.ibm.com/support/pages/security-bulletin-security-vulnerabilities-reported-against-ibm-verify-identity-access-and-ibm-security-verify-access
- https://pierrekim.github.io/blog/2024-11-01-ibm-security-verify-access-32-vulnerabilities.html
- https://inc.hynu.edu.cn/__local/E/BC/10/5BD3AEAA05472FE103C521ED612_0392AAC1_139540.pdf
---

# IBM Security Verify Access 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GZN-HMtxUMbI2R3cGn1AlrM06MpJ-RKas4pr2YLTrFYlhGTqSS7Vts7OeIu6Du_DmeucE6Y1W5qt1lZYnztlUcZ3pti2HDEO41uFccBU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：IBM Security Verify Access
- **收录日期**：2025-02-06
- **PoC 状态**：Not yet public

## 描述

IBM Security Verify Access（ISAM）是美国国际商业机器（IBM）公司的一款提高用户访问安全的服务。该服务通过使用基于风险的访问、单点登录、集成访问管理控制、身份联合以及移动多因子认证实现对Web、移动、IoT 和云技术等平台安全简单的访问 IBM Security Verify Access存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞，这可能允许攻击者执行从网站信任的用户传输的恶意和未经授权的操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/patchInfo/show/674456
- https://cve.circl.lu/vuln/cnvd-2025-06212
- https://www.ibm.com/support/pages/security-bulletin-security-vulnerabilities-have-been-found-ibm-verify-identity-access-and-ibm-security-verify-access-2
- https://cve.circl.lu/vuln/CVE-2024-35138
- https://www.cve.org/CVERecord?id=CVE-2024-35138
- https://devhub.checkmarx.com/cve-details/cve-2024-35138/
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-2431
- https://www.ibm.com/support/pages/security-bulletin-security-vulnerabilities-reported-against-ibm-verify-identity-access-and-ibm-security-verify-access
- https://pierrekim.github.io/blog/2024-11-01-ibm-security-verify-access-32-vulnerabilities.html
- https://inc.hynu.edu.cn/__local/E/BC/10/5BD3AEAA05472FE103C521ED612_0392AAC1_139540.pdf
