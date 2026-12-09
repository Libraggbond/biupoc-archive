---
title: WordPress plugin Job Board Manager 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: Job Board Manager
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zH-gi6UMKqOytzesISnQN67OQT786-u8LrV-OhVaV-FUj33lX8c0kmnNSHeCPzYIRsuGOlrcAyXpMRU90rJJQWubvvccDZsMgG1QtxbFwDZpVFEM9-A
references:
- https://patchstack.com/database/Wordpress/Plugin/job-board-manager/vulnerability/wordpress-job-board-manager-plugin-2-1-59-cross-site-request-forgery-csrf-vulnerability
- https://wpscan.com/vulnerability/531e0a98-5c6d-475a-9718-325ce2baa2b2/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/job-board-manager/job-board-manager-2159-cross-site-request-forgery
- https://nvd.nist.gov/vuln/detail/CVE-2025-24622
- https://cve.imfht.com/detail/CVE-2025-24622?lang=en
- https://avd.aliyun.com/detail?id=AVD-2025-30967
---

# WordPress plugin Job Board Manager 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zH-gi6UMKqOytzesISnQN67OQT786-u8LrV-OhVaV-FUj33lX8c0kmnNSHeCPzYIRsuGOlrcAyXpMRU90rJJQWubvvccDZsMgG1QtxbFwDZpVFEM9-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：Job Board Manager
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Job Board Manager 2.1.59版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造 (CSRF) 漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/Wordpress/Plugin/job-board-manager/vulnerability/wordpress-job-board-manager-plugin-2-1-59-cross-site-request-forgery-csrf-vulnerability
- https://wpscan.com/vulnerability/531e0a98-5c6d-475a-9718-325ce2baa2b2/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/job-board-manager/job-board-manager-2159-cross-site-request-forgery
- https://nvd.nist.gov/vuln/detail/CVE-2025-24622
- https://cve.imfht.com/detail/CVE-2025-24622?lang=en
- https://avd.aliyun.com/detail?id=AVD-2025-30967
