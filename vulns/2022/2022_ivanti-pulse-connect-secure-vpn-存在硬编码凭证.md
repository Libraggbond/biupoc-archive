---
title: Ivanti Pulse Connect Secure VPN 存在硬编码凭证
cve: ''
severity: 中危
type: 不安全的配置
vendor: ''
product: Ivanti Pulse Connect Secure VPN
published: '2022-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WdFG7HDT3nIan4gaqdbvI6Y5pRj9zIgp6SiqXi4rIZPjRxqGuCH82PL3zgr6jvpGLv4tzto3GUajHi9sH7Qnw5LnwF3S3cWGySFFqPyIiGQ
references:
- https://www.volexity.com/blog/2024/01/10/active-exploitation-of-two-zero-day-vulnerabilities-in-ivanti-connect-secure-vpn/
- https://cloud.google.com/blog/topics/threat-intelligence/investigating-ivanti-zero-day-exploitation/
- https://www.cybereason.com/blog/threat-alert-ivanti-connect-secure-vpn-zero-day-exploitation
- https://hub.ivanti.com/s/article/KB29805
- https://www.vanimpe.eu/2024/01/23/ivanti-vulnerabilties-recp/
- https://grokipedia.com/page/ivanti_pulse_connect_secure_data_breach
- https://northwave-cybersecurity.com/threat-response-critical-vulnerabilities-in-ivanti-connect-secure
- https://www.picussecurity.com/resource/blog/unc5221-cve-2025-22457-ivanti-connect-secure
- https://help.ivanti.com/ps/help/en_US/ICS/22.x/vtcg/credential-provider-auth-for-ics.htm
- https://www.defendedge.com/aa21-110a/
---

# Ivanti Pulse Connect Secure VPN 存在硬编码凭证

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WdFG7HDT3nIan4gaqdbvI6Y5pRj9zIgp6SiqXi4rIZPjRxqGuCH82PL3zgr6jvpGLv4tzto3GUajHi9sH7Qnw5LnwF3S3cWGySFFqPyIiGQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：不安全的配置
- **影响产品**：Ivanti Pulse Connect Secure VPN
- **收录日期**：2022-08-19
- **PoC 状态**：Not yet public

## 描述

Pulse Secure Pulse Connect Secure（又名PCS，前称Juniper Junos Pulse）是美国Pulse Secure公司的一套SSL VPN解决方案。 Ivanti Pulse Secure Pulse Connect Secure 9.1R12 之前版本存在安全漏洞，该漏洞源于在 targets.cgi 屏幕的 Maintenance > Push Configuration > Targets > Target Name 位置存储管理员密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.volexity.com/blog/2024/01/10/active-exploitation-of-two-zero-day-vulnerabilities-in-ivanti-connect-secure-vpn/
- https://cloud.google.com/blog/topics/threat-intelligence/investigating-ivanti-zero-day-exploitation/
- https://www.cybereason.com/blog/threat-alert-ivanti-connect-secure-vpn-zero-day-exploitation
- https://hub.ivanti.com/s/article/KB29805
- https://www.vanimpe.eu/2024/01/23/ivanti-vulnerabilties-recp/
- https://grokipedia.com/page/ivanti_pulse_connect_secure_data_breach
- https://northwave-cybersecurity.com/threat-response-critical-vulnerabilities-in-ivanti-connect-secure
- https://www.picussecurity.com/resource/blog/unc5221-cve-2025-22457-ivanti-connect-secure
- https://help.ivanti.com/ps/help/en_US/ICS/22.x/vtcg/credential-provider-auth-for-ics.htm
- https://www.defendedge.com/aa21-110a/
