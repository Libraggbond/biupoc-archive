---
title: Datart 反序列化远程命令执行漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: datart
product: Datart
published: '2025-04-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M92Lc5NGj6t790c-mJoHjoyl2T2HihPDBZCm1W2t10R1sapd3jLChCXicXuFFWVVKbL6f_lgpDrZirpliKFgpEXi4TyAfA
references:
- https://ddpoc.com/DVB-2025-9049.html
- https://avd.aliyun.com/detail?id=AVD-2024-12994
- https://nvd.nist.gov/vuln/detail/CVE-2024-12994
- https://www.sentinelone.com/vulnerability-database/cve-2025-56816/
- https://cvefeed.io/vuln/detail/CVE-2025-56816
- https://www.cve.org/CVERecord?id=CVE-2025-56816
- https://vuldb.com/?submit.464484
- https://github.com/xiaoxiaoranxxx/CVE-2025-56815
---

# Datart 反序列化远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M92Lc5NGj6t790c-mJoHjoyl2T2HihPDBZCm1W2t10R1sapd3jLChCXicXuFFWVVKbL6f_lgpDrZirpliKFgpEXi4TyAfA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：Datart
- **收录日期**：2025-04-07
- **PoC 状态**：Not yet public

## 描述

Datart是一个新一代的数据可视化开放平台，旨在支持各类企业数据可视化场景需求，如创建和使用报表、仪表板和大屏，进行可视化数据分析，构建可视化数据应用等。该系统某接口存在反序列化漏洞，攻击者可根据该漏洞获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9049.html
- https://avd.aliyun.com/detail?id=AVD-2024-12994
- https://nvd.nist.gov/vuln/detail/CVE-2024-12994
- https://www.sentinelone.com/vulnerability-database/cve-2025-56816/
- https://cvefeed.io/vuln/detail/CVE-2025-56816
- https://www.cve.org/CVERecord?id=CVE-2025-56816
- https://vuldb.com/?submit.464484
- https://github.com/xiaoxiaoranxxx/CVE-2025-56815
