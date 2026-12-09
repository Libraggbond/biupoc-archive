---
title: IBM Security Verify Access 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM Security Verify Access
published: '2025-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CvGeUB5XxFiXPX7Zfm8eJOdgr-qh4wUxI-x_-UJEAdAlegAtMelqO-FF7genALmL0cxCkpuva1oHdIPbVEOfUQzDePR3h3KS
references:
- https://cve.imfht.com/detail/CVE-2022-22370
- https://www.ibm.com/support/pages/security-bulletin-security-vulnerabilities-have-been-found-ibm-verify-identity-access-and-ibm-security-verify-access-2
- https://www.ibm.com/support/pages/security-bulletin-security-vulnerabilities-have-been-found-ibm-verify-identity-access-and-ibm-security-verify-access
- https://www.sentinelone.com/vulnerability-database/cve-2026-4364/
- https://nvd.nist.gov/vuln/detail/CVE-2026-4364
- https://zone.ci/vulns/ys/353901.html
- https://www.nsfocus.net/vulndb/116179
- https://www.ibm.com/support/pages/security-bulletin-cross-site-scripting-vulnerability-was-fixed-ibm-security-verify-access-product-0
- https://exchange.xforce.ibmcloud.com/vulnerabilities/209563
- https://avd.aliyun.com/detail?id=AVD-2026-1342
---

# IBM Security Verify Access 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CvGeUB5XxFiXPX7Zfm8eJOdgr-qh4wUxI-x_-UJEAdAlegAtMelqO-FF7genALmL0cxCkpuva1oHdIPbVEOfUQzDePR3h3KS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM Security Verify Access
- **收录日期**：2025-02-06
- **PoC 状态**：Not yet public

## 描述

IBM Security Verify Access（ISAM）是美国国际商业机器（IBM）公司的一款提高用户访问安全的服务。该服务通过使用基于风险的访问、单点登录、集成访问管理控制、身份联合以及移动多因子认证实现对Web、移动、IoT 和云技术等平台安全简单的访问 IBM Security Verify Access存在跨站脚本漏洞，该漏洞源于包含一个跨站脚本漏洞。此漏洞允许未经身份验证的攻击者在Web UI中嵌入任意JavaScript代码，从而改变预期功能，可能导致受信任会话中的凭据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2022-22370
- https://www.ibm.com/support/pages/security-bulletin-security-vulnerabilities-have-been-found-ibm-verify-identity-access-and-ibm-security-verify-access-2
- https://www.ibm.com/support/pages/security-bulletin-security-vulnerabilities-have-been-found-ibm-verify-identity-access-and-ibm-security-verify-access
- https://www.sentinelone.com/vulnerability-database/cve-2026-4364/
- https://nvd.nist.gov/vuln/detail/CVE-2026-4364
- https://zone.ci/vulns/ys/353901.html
- https://www.nsfocus.net/vulndb/116179
- https://www.ibm.com/support/pages/security-bulletin-cross-site-scripting-vulnerability-was-fixed-ibm-security-verify-access-product-0
- https://exchange.xforce.ibmcloud.com/vulnerabilities/209563
- https://avd.aliyun.com/detail?id=AVD-2026-1342
