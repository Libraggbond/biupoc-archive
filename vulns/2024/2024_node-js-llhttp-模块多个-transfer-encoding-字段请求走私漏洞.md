---
title: Node.js llhttp 模块多个 Transfer-Encoding 字段请求走私漏洞
cve: ''
severity: 中危
type: Other
vendor: nodejs
product: Node.js
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ityyq-AQijxCaauNDS39vE2Qeyb54YH6MeXReECWozI1dbq-w3ygs27Dg_tJ3CWjRRKFl9SFFsNmp1R8ODwoWatfdGUIfBV2HJtUu_2w7Fo048Y1UcBfFd0kjHojC45c9Q
references:
- https://nodejs.org/en/blog/vulnerability/july-2022-security-releases
- https://github.com/advisories/GHSA-5689-v88g-g6rv
- https://hackerone.com/reports/1524555
- https://hackerone.com/reports/1501679
- https://zeropath.com/blog/cve-2022-35256-nodejs-http-request-smuggling
- https://www.tenablecloud.cn/plugins/nessus/165633
- https://www.sentinelone.com/vulnerability-database/cve-2022-32213/
- https://research.jfrog.com/vulnerabilities/nodejs-http-smuggling-xray-231662/
- https://app.opencve.io/cve/?vendor=llhttp
- https://www.tenablecloud.cn/plugins/nessus/165634
- https://niubl.github.io/2021/05/02/http-request-smuggling-in-nodejs/
- https://hackerone.com/reports/1665156
---

# Node.js llhttp 模块多个 Transfer-Encoding 字段请求走私漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ityyq-AQijxCaauNDS39vE2Qeyb54YH6MeXReECWozI1dbq-w3ygs27Dg_tJ3CWjRRKFl9SFFsNmp1R8ODwoWatfdGUIfBV2HJtUu_2w7Fo048Y1UcBfFd0kjHojC45c9Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Other
- **影响产品**：Node.js
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

Node.js中存在一个HTTP请求走私漏洞。该漏洞是由于对Transfer-Encoding的输入验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nodejs.org/en/blog/vulnerability/july-2022-security-releases
- https://github.com/advisories/GHSA-5689-v88g-g6rv
- https://hackerone.com/reports/1524555
- https://hackerone.com/reports/1501679
- https://zeropath.com/blog/cve-2022-35256-nodejs-http-request-smuggling
- https://www.tenablecloud.cn/plugins/nessus/165633
- https://www.sentinelone.com/vulnerability-database/cve-2022-32213/
- https://research.jfrog.com/vulnerabilities/nodejs-http-smuggling-xray-231662/
- https://app.opencve.io/cve/?vendor=llhttp
- https://www.tenablecloud.cn/plugins/nessus/165634
- https://niubl.github.io/2021/05/02/http-request-smuggling-in-nodejs/
- https://hackerone.com/reports/1665156
