---
title: WordPress plugin Breeze Display 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gDLtZh7wer3HNEZ4FMwtPOs0vR3MGobZ-3wN3jXHaXVYmdP-5HqQ6fPM0f7hUoBUX033giiZLOV-QGvCupVFNCbo-d5uJahP2GxMInA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-3749
- https://hackhalt.com/threat/cve-2025-3749/
- https://access.redhat.com/security/cve/cve-2025-3749
- https://really-simple-ssl.com/vulnerability/e21eb066-8aea-496a-b119-b4bfb5eec7f5/
- https://avd.aquasec.com/nvd/2025/cve-2025-3749/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins
---

# WordPress plugin Breeze Display 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gDLtZh7wer3HNEZ4FMwtPOs0vR3MGobZ-3wN3jXHaXVYmdP-5HqQ6fPM0f7hUoBUX033giiZLOV-QGvCupVFNCbo-d5uJahP2GxMInA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-04-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Breeze Display 1.2.3及之前版本存在跨站脚本漏洞，该漏洞源于对cal_size参数输入清理和转义不足，可能导致存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-3749
- https://hackhalt.com/threat/cve-2025-3749/
- https://access.redhat.com/security/cve/cve-2025-3749
- https://really-simple-ssl.com/vulnerability/e21eb066-8aea-496a-b119-b4bfb5eec7f5/
- https://avd.aquasec.com/nvd/2025/cve-2025-3749/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins
