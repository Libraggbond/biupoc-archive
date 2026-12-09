---
title: Mediawiki OpenBadges Extension 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: mediawiki
product: MediaWiki
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1cpoFgKeNUCvqUjL54aVtr-y6U0iYiVK6QDeyfZQAoVBGXUlhZLxCltIHGaB8svuLuHmxr4pXEXf9RrximDO_qMOYqadJBWgY0IXEQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-23080
- https://phabricator.wikimedia.org/T381220
- https://cve.imfht.com/detail/CVE-2025-23080
- https://cve.imfht.com/product/Mediawiki%20-%20OpenBadges%20Extension
- https://lists.wikimedia.org/hyperkitty/list/mediawiki-announce@lists.wikimedia.org/thread/7FVLRF77HRBRY23UFLLJYYT6SNCGJUMY/
- https://security.wikimedia.org/hall-of-fame/
---

# Mediawiki OpenBadges Extension 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1cpoFgKeNUCvqUjL54aVtr-y6U0iYiVK6QDeyfZQAoVBGXUlhZLxCltIHGaB8svuLuHmxr4pXEXf9RrximDO_qMOYqadJBWgY0IXEQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：MediaWiki
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Mediawiki OpenBadges Extension是美国维基媒体（Wikimedia）基金会的一个扩展。 Mediawiki OpenBadges Extension存在跨站脚本漏洞。攻击者利用该漏洞可以执行跨站脚本攻击。以下版本受到影响：1.39.X版本至1.39.11之前版本、1.41.X版本至1.41.3之前版本和1.42.X版本至1.42.2之前版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-23080
- https://phabricator.wikimedia.org/T381220
- https://cve.imfht.com/detail/CVE-2025-23080
- https://cve.imfht.com/product/Mediawiki%20-%20OpenBadges%20Extension
- https://lists.wikimedia.org/hyperkitty/list/mediawiki-announce@lists.wikimedia.org/thread/7FVLRF77HRBRY23UFLLJYYT6SNCGJUMY/
- https://security.wikimedia.org/hall-of-fame/
