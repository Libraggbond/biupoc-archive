---
title: YesWiki 跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: yeswiki
product: YesWiki
published: '2025-05-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eMOoJzt-kUA1vQcRVNZSls3PVeCuVi0PxzUdpB6e0Ow7wBUu0AtJdT1imwou2sS0llIpzTI
references:
- https://juejin.cn/post/7496341294567931955
- https://www.hws.com/help/tech/1875.html
- https://www.cnblogs.com/huweishen/p/18737805
- http://www.sxxdckj.com/cms/a/YesWiki-kua-zhan-jue-ben-lou-dong-CNVD-2025-03330.html
- https://avd.aliyun.com/detail?id=AVD-2025-24018
- https://www.knowsafe.com/ti/info/0/996061
- https://nvd.nist.gov/vuln/detail/CVE-2025-46346
- https://z0enix.medium.com/cve-2025-24017-unauthenticated-dom-based-xss-in-yeswiki-4-4-5-cbe478e45119
- https://github.com/YesWiki/yeswiki/security/advisories/GHSA-ggqx-43h2-55jp
- https://nvd.nist.gov/vuln/detail/CVE-2026-34598
- https://github.com/YesWiki/yeswiki/security/advisories/GHSA-2f8p-qqx2-gwr2
- https://cve.imfht.com/detail/CVE-2025-46550
---

# YesWiki 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eMOoJzt-kUA1vQcRVNZSls3PVeCuVi0PxzUdpB6e0Ow7wBUu0AtJdT1imwou2sS0llIpzTI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：YesWiki
- **收录日期**：2025-05-02
- **PoC 状态**：Not yet public

## 描述

YesWiki是法国YesWiki组织的一个用 PHP 编写的 wiki 系统。用于以协作方式创建和管理网站。 YesWiki 4.5.4之前版本存在跨站脚本漏洞，该漏洞源于文件上传表单存在反射型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://juejin.cn/post/7496341294567931955
- https://www.hws.com/help/tech/1875.html
- https://www.cnblogs.com/huweishen/p/18737805
- http://www.sxxdckj.com/cms/a/YesWiki-kua-zhan-jue-ben-lou-dong-CNVD-2025-03330.html
- https://avd.aliyun.com/detail?id=AVD-2025-24018
- https://www.knowsafe.com/ti/info/0/996061
- https://nvd.nist.gov/vuln/detail/CVE-2025-46346
- https://z0enix.medium.com/cve-2025-24017-unauthenticated-dom-based-xss-in-yeswiki-4-4-5-cbe478e45119
- https://github.com/YesWiki/yeswiki/security/advisories/GHSA-ggqx-43h2-55jp
- https://nvd.nist.gov/vuln/detail/CVE-2026-34598
- https://github.com/YesWiki/yeswiki/security/advisories/GHSA-2f8p-qqx2-gwr2
- https://cve.imfht.com/detail/CVE-2025-46550
