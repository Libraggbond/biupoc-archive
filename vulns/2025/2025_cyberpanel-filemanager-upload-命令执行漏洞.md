---
title: CyberPanel /filemanager/upload 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行
vendor: cyberpanel
product: CyberPanel
published: '2025-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RM8Kh9S5pru2Arx9tlV1TC_9HWe5KGXvJEm3-ywJCkZj107f7EMVD9Vq_ZUwu-KEVAPc8xwG1kiZXQ9gZOttbP0QB6rqkB43jH2H3A
references:
- https://cn-sec.com/archives/3387854.html
- https://stack.chaitin.com/vuldb/detail/3536dc33-99a1-43c7-8d76-1f0132dec862
- https://blog.csdn.net/mashiro_hibiki/article/details/143635280
- https://cve.imfht.com/detail/CVE-2024-51568
- https://nvd.nist.gov/vuln/detail/CVE-2024-51568
- https://www.sentinelone.com/vulnerability-database/cve-2024-51568/
- https://github.com/projectdiscovery/nuclei-templates/issues/13045
- https://censys.com/advisory/cve-2024-51567/
- https://dreyand.rs/code/review/2024/10/27/what-are-my-options-cyberpanel-v236-pre-auth-rce
- https://blog.csdn.net/m0_46381222/article/details/143423334
---

# CyberPanel /filemanager/upload 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RM8Kh9S5pru2Arx9tlV1TC_9HWe5KGXvJEm3-ywJCkZj107f7EMVD9Vq_ZUwu-KEVAPc8xwG1kiZXQ9gZOttbP0QB6rqkB43jH2H3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：CyberPanel
- **收录日期**：2025-07-29
- **PoC 状态**：Not yet public

## 描述

CyberPanel是一个开源的Web控制面板，它提供了一个用户友好的界面，用于管理网站、电子邮件、数据库、FTP账户等。CyberPanel旨在简化网站管理任务，使非技术用户也能轻松管理自己的在线资源。该漏洞源于filemanager/upload接口未做身份验证和参数过滤，未授权的攻击者可以通过此接口远程加载恶意文件获取服务器权限，从而造成数据泄露、服务器被接管等严重的后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3387854.html
- https://stack.chaitin.com/vuldb/detail/3536dc33-99a1-43c7-8d76-1f0132dec862
- https://blog.csdn.net/mashiro_hibiki/article/details/143635280
- https://cve.imfht.com/detail/CVE-2024-51568
- https://nvd.nist.gov/vuln/detail/CVE-2024-51568
- https://www.sentinelone.com/vulnerability-database/cve-2024-51568/
- https://github.com/projectdiscovery/nuclei-templates/issues/13045
- https://censys.com/advisory/cve-2024-51567/
- https://dreyand.rs/code/review/2024/10/27/what-are-my-options-cyberpanel-v236-pre-auth-rce
- https://blog.csdn.net/m0_46381222/article/details/143423334
