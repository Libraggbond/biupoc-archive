---
title: Zulip server 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: Zulip
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZjuUdTX2_rQqjKSPhq6EdGXu6NCyDRBvqM2k0S1P3zbxGaRGDjJQOyKHj7lekDIWbUa-K9pRO8OUpw
references:
- https://www.knowsafe.com/ti/info/0/993435
- https://vulners.com/cve/CVE-2024-56136
- https://nvd.nist.gov/vuln/detail/CVE-2025-25195
- https://hossted.com/knowledge-base/newsflash/communication-and-collaboration/communication/zulip-information-disclosure-vulnerability-in-zulip-server/
- https://blog.zulip.com/2025/01/16/zulip-server-9-4-security-release/
- https://vuldb.com/?id.292161
- https://nvd.nist.gov/vuln/detail/CVE-2025-27149
- https://github.com/zulip/zulip/security/advisories/GHSA-f47p-xjqq-g28w
- https://www.cnvd.org.cn/patchInfo/show/326896
- https://blog.zulip.com/2020/04/01/zulip-server-2-1-3-security-release/
---

# Zulip server 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZjuUdTX2_rQqjKSPhq6EdGXu6NCyDRBvqM2k0S1P3zbxGaRGDjJQOyKHj7lekDIWbUa-K9pRO8OUpw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Zulip
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

Zulip server是美国Zulip公司的一款开源的团队聊天应用程序。 Zulip server 7.0版本至9.4之前版本存在信息泄露漏洞，该漏洞源于容易受到信息泄露攻击，未经身份验证的用户可以发出请求并确定用户是否正在使用电子邮件地址。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/993435
- https://vulners.com/cve/CVE-2024-56136
- https://nvd.nist.gov/vuln/detail/CVE-2025-25195
- https://hossted.com/knowledge-base/newsflash/communication-and-collaboration/communication/zulip-information-disclosure-vulnerability-in-zulip-server/
- https://blog.zulip.com/2025/01/16/zulip-server-9-4-security-release/
- https://vuldb.com/?id.292161
- https://nvd.nist.gov/vuln/detail/CVE-2025-27149
- https://github.com/zulip/zulip/security/advisories/GHSA-f47p-xjqq-g28w
- https://www.cnvd.org.cn/patchInfo/show/326896
- https://blog.zulip.com/2020/04/01/zulip-server-2-1-3-security-release/
