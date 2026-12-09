---
title: SmarterMail 存在任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: ''
product: SmarterMail
published: '2026-01-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GKcybkGQGcm67Fn2Ike7zuiE4g_6vMqw5uZrXdEiVWh8Zs6o3uGh3lb3_UUtmMZSyygqCcwkpQAQZkkTWEvkQP0AHOvO
references:
- https://cloud.tencent.com/developer/article/2612397
- https://www.ihonker.com/thread-34104-1-1.html
- https://security.zone.ci/aliyun/ali_nonvd/268885.html
- https://fortiguard.fortinet.com/cn/outbreak-alert/smartertools-smartermail-rce
- https://ccb.belgium.be/advisories/warning-critical-unauthenticated-arbitrary-file-upload-vulnerability-smartermail-server
- https://censys.com/advisory/cve-2025-52691/
- https://www.sentinelone.com/vulnerability-database/cve-2025-52691/
- https://nvd.nist.gov/vuln/detail/CVE-2025-52691
- https://github.com/yt2w/CVE-2025-52691
- https://labs.watchtowrlabs.com/do-smart-people-ever-say-theyre-smart-smartertools-smartermail-pre-auth-rce-cve-2025-52691/
- https://rodelllemit.medium.com/replicating-cve-2025-52691-an-rce-via-unauthenticated-arbitrary-file-upload-critical-vulnerability-e6c796270192
- https://horizon3.ai/attack-research/vulnerabilities/cve-2025-52691/
- https://www.tenable.com/plugins/nessus/297222
- https://www.coresecurity.com/core-labs/exploits/smartermail-unauthenticated-arbitrary-file-upload-exploit
---

# SmarterMail 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GKcybkGQGcm67Fn2Ike7zuiE4g_6vMqw5uZrXdEiVWh8Zs6o3uGh3lb3_UUtmMZSyygqCcwkpQAQZkkTWEvkQP0AHOvO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：SmarterMail
- **收录日期**：2026-01-22
- **PoC 状态**：Not yet public

## 描述

SmarterMail 存在任意文件上传漏洞，攻击者可以通过该漏洞上传恶意文件，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/2612397
- https://www.ihonker.com/thread-34104-1-1.html
- https://security.zone.ci/aliyun/ali_nonvd/268885.html
- https://fortiguard.fortinet.com/cn/outbreak-alert/smartertools-smartermail-rce
- https://ccb.belgium.be/advisories/warning-critical-unauthenticated-arbitrary-file-upload-vulnerability-smartermail-server
- https://censys.com/advisory/cve-2025-52691/
- https://www.sentinelone.com/vulnerability-database/cve-2025-52691/
- https://nvd.nist.gov/vuln/detail/CVE-2025-52691
- https://github.com/yt2w/CVE-2025-52691
- https://labs.watchtowrlabs.com/do-smart-people-ever-say-theyre-smart-smartertools-smartermail-pre-auth-rce-cve-2025-52691/
- https://rodelllemit.medium.com/replicating-cve-2025-52691-an-rce-via-unauthenticated-arbitrary-file-upload-critical-vulnerability-e6c796270192
- https://horizon3.ai/attack-research/vulnerabilities/cve-2025-52691/
- https://www.tenable.com/plugins/nessus/297222
- https://www.coresecurity.com/core-labs/exploits/smartermail-unauthenticated-arbitrary-file-upload-exploit
