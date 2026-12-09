---
title: OpenMetadata存在默认账号密码
cve: ''
severity: 高危
type: 弱口令
vendor: open-metadata
product: OpenMetadata
published: '2025-08-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/07EntzVgh_Uh1arOUiDWuakjsWLOvmB9VG06kQRVgUHyvW8eWw8AyFE7kbqOobO7pOZshI6S4lA1O_6sNOb_
references:
- https://docs.open-metadata.org/v1.11.x/deployment/security/basic-auth
- https://wh0am1i.com/2024/04/17/OpenMetadata-auth-bypass-and-spel-injection/index.html
- https://docs.open-metadata.org/v1.12.x/quick-start/local-docker-deployment
- https://github.com/open-metadata/OpenMetadata/discussions/14073
- https://blog.csdn.net/yijian0645/article/details/136617195
- https://atlan.com/openmetadata-setup/
- https://open-metadata.org/cve-list
- https://www.microsoft.com/en-us/security/blog/2024/04/17/attackers-exploiting-new-critical-openmetadata-vulnerabilities-on-kubernetes-clusters/
- https://nvd.nist.gov/vuln/detail/cve-2024-28255
- https://github.com/open-metadata/OpenMetadata/security/advisories/GHSA-6wx7-qw5p-wh84
---

# OpenMetadata存在默认账号密码

> 数据来源：[BiuPoC](https://poc.biu.life/ti/07EntzVgh_Uh1arOUiDWuakjsWLOvmB9VG06kQRVgUHyvW8eWw8AyFE7kbqOobO7pOZshI6S4lA1O_6sNOb_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：OpenMetadata
- **收录日期**：2025-08-25
- **PoC 状态**：Not yet public

## 描述

OpenMetadata存在默认账号密码，攻击者可以登录后台获取后台权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://docs.open-metadata.org/v1.11.x/deployment/security/basic-auth
- https://wh0am1i.com/2024/04/17/OpenMetadata-auth-bypass-and-spel-injection/index.html
- https://docs.open-metadata.org/v1.12.x/quick-start/local-docker-deployment
- https://github.com/open-metadata/OpenMetadata/discussions/14073
- https://blog.csdn.net/yijian0645/article/details/136617195
- https://atlan.com/openmetadata-setup/
- https://open-metadata.org/cve-list
- https://www.microsoft.com/en-us/security/blog/2024/04/17/attackers-exploiting-new-critical-openmetadata-vulnerabilities-on-kubernetes-clusters/
- https://nvd.nist.gov/vuln/detail/cve-2024-28255
- https://github.com/open-metadata/OpenMetadata/security/advisories/GHSA-6wx7-qw5p-wh84
