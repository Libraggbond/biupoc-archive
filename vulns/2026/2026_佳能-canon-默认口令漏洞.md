---
title: 佳能 Canon 默认口令漏洞
cve: ''
severity: 中危
type: 两高一弱2025,默认口令
vendor: ''
product: 佳能Canon
published: '2026-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PsTn-u-XpMpflEYqJrau2-gtA5uN-iWHHOtF7y_kKEGeJ2GS506tfbBVoZls_HlT9VQjf4LM4EkMKQ
references:
- https://www.ddpoc.com/DVB-2022-3207.html
- https://cve.imfht.com/detail/CVE-2013-4613
- https://www.canon.com.cn/supports/announce/security/2972.html
- https://hk.canon/zh_HK/support/regarding-measure-against-rsa-key-generation-vulnerability-for-enterprise-small-office-multifunction-printers-laser-printers-and-inkjet-printers/notice
- https://www.twcert.org.tw/newepaper/cp-67-2500-df590-3.html
- https://cve.imfht.com/detail/CVE-2013-4614
- https://psirt.canon/advisory-information/cp2026-003/
- https://sg.canon/en/support/vulnerability-mitigation-against-smtp-ldap-passback/notice
- https://www.passwarden.com/help/use-cases/canon-default-password
- https://pentest-tools.com/vulnerabilities-exploits/canon-printers-authentication-bypass-vulnerability-jul-2018_15007
---

# 佳能 Canon 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PsTn-u-XpMpflEYqJrau2-gtA5uN-iWHHOtF7y_kKEGeJ2GS506tfbBVoZls_HlT9VQjf4LM4EkMKQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：两高一弱2025,默认口令
- **影响产品**：佳能Canon
- **收录日期**：2026-01-05
- **PoC 状态**：Not yet public

## 描述

2025 年 5 月 19 日，Canon Inc. 发布安全建议，警告客户其多种打印机存在严重漏洞，包括 CVE-2025-3078 和 CVE-2025-3079。这些漏洞的 CVSS v3.1 基本评分为 8.7，属于高严重性。漏洞的核心机制涉及保护不足的凭据（CWE-522），即 Canon 设备在没有足够保护的情况下传输外部服务的身份验证信息。攻击者若获得管理权限，可将设备身份验证请求重定向到恶意服务器，获取 SMTP/LDAP 连接凭据。此外，也有一些佳能打印机存在默认密码简单的情况，如佳能 3800 打印机默认密码为六位数字且未加密，容易被破解。为防范此类漏洞，用户应将默认密码更改为强密码，包含大小写字母、数字和特殊字符，并定期更换。同时，启用多重身份验证（MFA），避免将设备直接连接到公共互联网，实施网络分段，监控设备访问日志。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3207.html
- https://cve.imfht.com/detail/CVE-2013-4613
- https://www.canon.com.cn/supports/announce/security/2972.html
- https://hk.canon/zh_HK/support/regarding-measure-against-rsa-key-generation-vulnerability-for-enterprise-small-office-multifunction-printers-laser-printers-and-inkjet-printers/notice
- https://www.twcert.org.tw/newepaper/cp-67-2500-df590-3.html
- https://cve.imfht.com/detail/CVE-2013-4614
- https://psirt.canon/advisory-information/cp2026-003/
- https://sg.canon/en/support/vulnerability-mitigation-against-smtp-ldap-passback/notice
- https://www.passwarden.com/help/use-cases/canon-default-password
- https://pentest-tools.com/vulnerabilities-exploits/canon-printers-authentication-bypass-vulnerability-jul-2018_15007
