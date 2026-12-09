---
title: wordpress /wp-json/wp/v2/users 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: wordpress
product: wordpress
published: '2025-10-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zL8-QrxSa9hEMKfvlvPGxFMRft4A5n0VTLaR-K75i0o6SvHAo5gJ7NCN-gVac7lIBFbvHKFUrIuCdnlcUW8kfNkIbHiG22H8NA
references:
- https://www.wpcom.cn/tutorial/301.html
- https://avd.aliyun.com/detail?id=AVD-2017-5487
- https://cloud.tencent.com/developer/article/1773433
- https://www.seoceo.cn/news/cjwt_761.html
- https://www.music4x.com/post/13264
- https://wordpress.org/support/topic/preventing-wp-json-wp-v2-users-to-expose-users/
- https://hackerone.com/reports/1735586
- https://nvd.nist.gov/vuln/detail/cve-2017-5487
- https://www.wenzhan.cc/article/218
- https://github.com/K3ysTr0K3R/CVE-2017-5487-EXPLOIT
- https://wpscan.com/vulnerability/ec8c295f-0ab4-4ab9-9a3a-38e9d64e12d3/
- https://medium.com/@noorsaper64/%EF%B8%8F-sensitive-data-exposure-via-wp-json-in-wordpress-d1dee7318d3b
- https://gosecure.ai/blog/2021/03/16/6-ways-to-enumerate-wordpress-users/
- https://benryan.com.au/blog/wordpress-rest-api-security-hardening
---

# wordpress /wp-json/wp/v2/users 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zL8-QrxSa9hEMKfvlvPGxFMRft4A5n0VTLaR-K75i0o6SvHAo5gJ7NCN-gVac7lIBFbvHKFUrIuCdnlcUW8kfNkIbHiG22H8NA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：wordpress
- **收录日期**：2025-10-17
- **PoC 状态**：Not yet public

## 描述

WordPress 的 wp-json/wp/v2/users 接口可能会泄露用户信息，例如用户名和 ID。这种漏洞主要出现在启用了 REST API 的 WordPress 网站中，攻击者可以通过简单的 GET 请求获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wpcom.cn/tutorial/301.html
- https://avd.aliyun.com/detail?id=AVD-2017-5487
- https://cloud.tencent.com/developer/article/1773433
- https://www.seoceo.cn/news/cjwt_761.html
- https://www.music4x.com/post/13264
- https://wordpress.org/support/topic/preventing-wp-json-wp-v2-users-to-expose-users/
- https://hackerone.com/reports/1735586
- https://nvd.nist.gov/vuln/detail/cve-2017-5487
- https://www.wenzhan.cc/article/218
- https://github.com/K3ysTr0K3R/CVE-2017-5487-EXPLOIT
- https://wpscan.com/vulnerability/ec8c295f-0ab4-4ab9-9a3a-38e9d64e12d3/
- https://medium.com/@noorsaper64/%EF%B8%8F-sensitive-data-exposure-via-wp-json-in-wordpress-d1dee7318d3b
- https://gosecure.ai/blog/2021/03/16/6-ways-to-enumerate-wordpress-users/
- https://benryan.com.au/blog/wordpress-rest-api-security-hardening
