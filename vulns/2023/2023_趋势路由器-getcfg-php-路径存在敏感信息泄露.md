---
title: 趋势路由器 /getcfg.php 路径存在敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: 趋势路由器
published: '2023-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ltt6wdtkam5uI7fecEOnpqREr7Uu4H3yVeSmUZ3BrhhUhdNjIcepKHDTshD3yVKlpM5VdsO65ELEB1GtCPiFDcDpIa62fIKa8Rk6aWpAhGi5qckhrw
references:
- https://www.ddpoc.com/DVB-2021-673.html
- https://www.fortiguard.com/encyclopedia/ips/44585/dlink-dir-800-series-getcfg-php-information-disclosure
- https://nvd.nist.gov/vuln/detail/CVE-2024-57045
- https://www.sentinelone.com/vulnerability-database/cve-2021-40655/
- https://nvd.nist.gov/vuln/detail/CVE-2022-28956
- https://cloud.tencent.com/developer/article/1063226
- https://cve.imfht.com/detail/CVE-2018-7034?lang=en
- https://zone.ci/AnQuanKe/AnQuanKeInfo/175005.html
- https://github.com/Shuanunio/CVE_Requests/blob/main/D-Link/DIR-859/ACL%20bypass%20Vulnerability%20in%20D-Link%20DIR-859.md
- https://vulncheck.com/blog/moobot-uses-fake-vulnerability
---

# 趋势路由器 /getcfg.php 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ltt6wdtkam5uI7fecEOnpqREr7Uu4H3yVeSmUZ3BrhhUhdNjIcepKHDTshD3yVKlpM5VdsO65ELEB1GtCPiFDcDpIa62fIKa8Rk6aWpAhGi5qckhrw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：趋势路由器
- **收录日期**：2023-03-27
- **PoC 状态**：Not yet public

## 描述

TEW-751DR\TEW-752DRU\TEW-733GR是TrendNET趋势公司的路由器产品。 TrendNET路由器设备存在信息泄露漏洞，攻击者可利用漏洞在无需登录情况下获得admin用户密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-673.html
- https://www.fortiguard.com/encyclopedia/ips/44585/dlink-dir-800-series-getcfg-php-information-disclosure
- https://nvd.nist.gov/vuln/detail/CVE-2024-57045
- https://www.sentinelone.com/vulnerability-database/cve-2021-40655/
- https://nvd.nist.gov/vuln/detail/CVE-2022-28956
- https://cloud.tencent.com/developer/article/1063226
- https://cve.imfht.com/detail/CVE-2018-7034?lang=en
- https://zone.ci/AnQuanKe/AnQuanKeInfo/175005.html
- https://github.com/Shuanunio/CVE_Requests/blob/main/D-Link/DIR-859/ACL%20bypass%20Vulnerability%20in%20D-Link%20DIR-859.md
- https://vulncheck.com/blog/moobot-uses-fake-vulnerability
