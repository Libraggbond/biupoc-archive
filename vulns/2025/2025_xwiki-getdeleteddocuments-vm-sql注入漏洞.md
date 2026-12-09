---
title: XWiki getdeleteddocuments.vm SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: xwiki
product: XWiki
published: '2025-07-25 18:01:40'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/08Zpt8V8iFd6O9Nd3xnVZbaSFyAu0UZ_GvKfEc9I3lCbpxRJF3PI5zO9-cqLSSBDHvPOgzp70pwVofFCnRPa5ixYLL5C
references:
- https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-vr59-gm53-v7cq
- https://nvd.nist.gov/vuln/detail/CVE-2025-32429
- https://www.exploit-db.com/exploits/52384
- https://github.com/byteReaper77/CVE-2025-32429
- https://cloud.tencent.com/developer/article/2549789
- https://avd.aliyun.com/detail?id=AVD-2025-32429
- https://jira.xwiki.org/browse/XWIKI-23093
- https://osv.dev/vulnerability/CVE-2025-32429
---

# XWiki getdeleteddocuments.vm SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/08Zpt8V8iFd6O9Nd3xnVZbaSFyAu0UZ_GvKfEc9I3lCbpxRJF3PI5zO9-cqLSSBDHvPOgzp70pwVofFCnRPa5ixYLL5C) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：XWiki
- **收录日期**：2025-07-25 18:01:40
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-vr59-gm53-v7cq
- https://nvd.nist.gov/vuln/detail/CVE-2025-32429
- https://www.exploit-db.com/exploits/52384
- https://github.com/byteReaper77/CVE-2025-32429
- https://cloud.tencent.com/developer/article/2549789
- https://avd.aliyun.com/detail?id=AVD-2025-32429
- https://jira.xwiki.org/browse/XWIKI-23093
- https://osv.dev/vulnerability/CVE-2025-32429
