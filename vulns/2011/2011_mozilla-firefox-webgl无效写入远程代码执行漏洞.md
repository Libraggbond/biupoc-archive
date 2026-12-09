---
title: Mozilla Firefox WebGL无效写入远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Mozilla Firefox
published: '2011-07-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fp0VFwoNUbIND18Ns6PzZoTWIHSsUPoc6OEF7nKhc1xIc4UG7Nyrs0w4LgBs3P1Bs-CA_5JMl4OHYtV1CPRWqBjvWYeZhVkrQ7ZNgj7V6ro_2lpk
references:
- https://www.mozilla.org/en-US/security/advisories/mfsa2016-53/
- http://www.linuxidc.com/Linux/2011-06/37718.htm
- https://www.tenablecloud.cn/plugins/nessus/91547
- https://www.anquanke.com/post/id/292079
- https://cert.kenet.or.ke/cve-2025-4082-mozilla-firefox-webgl-out-bounds-read-rce
- https://www.sentinelone.com/vulnerability-database/cve-2023-6856/
- https://www.mozilla.org/en-US/security/advisories/mfsa2025-30/
- https://security.snyk.io/vuln/SNYK-UNMANAGED-FIREFOX-13893790
---

# Mozilla Firefox WebGL无效写入远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fp0VFwoNUbIND18Ns6PzZoTWIHSsUPoc6OEF7nKhc1xIc4UG7Nyrs0w4LgBs3P1Bs-CA_5JMl4OHYtV1CPRWqBjvWYeZhVkrQ7ZNgj7V6ro_2lpk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Mozilla Firefox
- **收录日期**：2011-07-01
- **PoC 状态**：Not yet public

## 描述

Firefox是一款非常流行的开源WEB浏览器。Mozilla Firefox 4.x至4.0.1版本在使用WebGL时存在远程代码执行漏洞。不同域中的图形可加载到WebGL结构中，每个像素可用着色程序渲染为canvas元素，造成WebGL结构创建者可读的相似图形。远程攻击者可利用该漏洞在受影响应用程序上下文中执行任意代码，使受影响应用程序崩溃，造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.mozilla.org/en-US/security/advisories/mfsa2016-53/
- http://www.linuxidc.com/Linux/2011-06/37718.htm
- https://www.tenablecloud.cn/plugins/nessus/91547
- https://www.anquanke.com/post/id/292079
- https://cert.kenet.or.ke/cve-2025-4082-mozilla-firefox-webgl-out-bounds-read-rce
- https://www.sentinelone.com/vulnerability-database/cve-2023-6856/
- https://www.mozilla.org/en-US/security/advisories/mfsa2025-30/
- https://security.snyk.io/vuln/SNYK-UNMANAGED-FIREFOX-13893790
