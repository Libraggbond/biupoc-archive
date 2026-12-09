---
title: XWiki.org XWiki导入栏反射型跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: xwiki
product: XWiki
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ep1M3HwB7ONjk7QzH4pVvUdluJ9O4G5bE6ejjOTgD-BbIDyFUAFLXh2SfCVQO7M86_d62VkszOuOfghUOJReI7sQfREFw2OZRdHWrg
references:
- https://www.gm7.org/archives/49884
- https://www.nsfocus.net/vulndb/142985
- https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-wvqx-m5px-6cmp
- https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-w4fj-87j5-f25c
- https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-m9x4-w7p9-mxhx
- https://nvd.nist.gov/vuln/detail/CVE-2025-24893
- https://avd.aliyun.com/detail?id=AVD-2025-32430
- https://www.cnvd.org.cn/patchInfo/show/2491
- https://www.xwiki.org/xwiki/bin/view/Documentation/AdminGuide/Security
- https://www.xwiki.org/xwiki/bin/view/Documentation/DevGuide/Security/
---

# XWiki.org XWiki导入栏反射型跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ep1M3HwB7ONjk7QzH4pVvUdluJ9O4G5bE6ejjOTgD-BbIDyFUAFLXh2SfCVQO7M86_d62VkszOuOfghUOJReI7sQfREFw2OZRdHWrg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：XWiki
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

在XWiki上发现了一个反射型跨站脚本漏洞，该漏洞是由于对导入栏视图的editor和section参数验证不充分造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/49884
- https://www.nsfocus.net/vulndb/142985
- https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-wvqx-m5px-6cmp
- https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-w4fj-87j5-f25c
- https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-m9x4-w7p9-mxhx
- https://nvd.nist.gov/vuln/detail/CVE-2025-24893
- https://avd.aliyun.com/detail?id=AVD-2025-32430
- https://www.cnvd.org.cn/patchInfo/show/2491
- https://www.xwiki.org/xwiki/bin/view/Documentation/AdminGuide/Security
- https://www.xwiki.org/xwiki/bin/view/Documentation/DevGuide/Security/
