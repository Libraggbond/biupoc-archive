---
title: Mozilla Firefox/Thunderbird远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Mozilla Firefox Thunderbird
published: '2011-12-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W6RBlxeWg06gcU3R8He9sXyD6w4-n4cK8LZNwCd4o_Hk8QAXq4shOjJJ6SZU0SjMN6OJIluPxBJGcsKRyjX1L-BmZKroyaE5bAbhkpbB
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-19988
- https://www.anquanke.com/post/id/292079
- https://www.sentinelone.com/vulnerability-database/cve-2026-0892/
- https://blog.nsfocus.net/firefox-remote-code-execution-vulnerability/
- https://www.cnvd.org.cn/patchInfo/show/47802
- https://www.sentinelone.com/vulnerability-database/cve-2025-6435/
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-16372
- https://cyble.com/blog/cert-in-reports-multiple-mozilla-vulnerabilities/
- https://www.sentinelone.com/vulnerability-database/cve-2025-8040/
- https://nvd.nist.gov/vuln/detail/cve-2024-9680
- https://www.mozilla.org/en-US/security/known-vulnerabilities/thunderbird/
- https://www.mozilla.org/en-US/security/known-vulnerabilities/firefox/
- https://www.broadcom.com/support/security-center/protection-bulletin/cve-2024-9680-mozilla-firefox-remote-code-execution-vulnerability
- https://www.threatlocker.com/blog/firefox-remote-code-execution
---

# Mozilla Firefox/Thunderbird远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W6RBlxeWg06gcU3R8He9sXyD6w4-n4cK8LZNwCd4o_Hk8QAXq4shOjJJ6SZU0SjMN6OJIluPxBJGcsKRyjX1L-BmZKroyaE5bAbhkpbB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Mozilla Firefox Thunderbird
- **收录日期**：2011-12-21
- **PoC 状态**：Not yet public

## 描述

Firefox是一款非常流行的开源WEB浏览器。Thunderbird是一个邮件客户端，支持IMAP、POP邮件协议以及HTML邮件格式。Mozilla Firefox和Thunderbird在实现上存在远程代码执行漏洞。攻击者可利用漏该洞执行任意代码，攻击失败可能导致拒绝服务。Firefox 3.6.25版本和Thunderbird 3.1.17版本中存在该漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2026-19988
- https://www.anquanke.com/post/id/292079
- https://www.sentinelone.com/vulnerability-database/cve-2026-0892/
- https://blog.nsfocus.net/firefox-remote-code-execution-vulnerability/
- https://www.cnvd.org.cn/patchInfo/show/47802
- https://www.sentinelone.com/vulnerability-database/cve-2025-6435/
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-16372
- https://cyble.com/blog/cert-in-reports-multiple-mozilla-vulnerabilities/
- https://www.sentinelone.com/vulnerability-database/cve-2025-8040/
- https://nvd.nist.gov/vuln/detail/cve-2024-9680
- https://www.mozilla.org/en-US/security/known-vulnerabilities/thunderbird/
- https://www.mozilla.org/en-US/security/known-vulnerabilities/firefox/
- https://www.broadcom.com/support/security-center/protection-bulletin/cve-2024-9680-mozilla-firefox-remote-code-execution-vulnerability
- https://www.threatlocker.com/blog/firefox-remote-code-execution
