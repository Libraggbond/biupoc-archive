---
title: PostgreSQL JDBC 驱动远程代码执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: postgresql
product: PostgreSQL
published: '2022-02-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nM04OzQRF90W4Tcu1a7sDXOqSUMJXecYFX8Osmh9hFEr4SDNHRTay2LbI_t7EB7WKHqeiXNyRrymcyCt3VE8EhEV6R6wlk7YHg
references:
- https://www.h3c.com/cn/d_202207/1644521_30003_0.htm
- https://rivers.chaitin.cn/blog/cq9528p0lnechd244jdg
- https://avd.aliyun.com/detail?id=AVD-2022-21724
- http://www.bmth666.cn/2023/10/11/CVE-2022-21724-PostgreSQL-JDBC-Driver-RCE/index.html
- https://nvd.nist.gov/vuln/detail/CVE-2022-21724
- https://github.com/pgjdbc/pgjdbc/security/advisories/GHSA-v7wg-cpwc-24m4
- https://www.sentinelone.com/vulnerability-database/cve-2022-21724/
- https://cloud.tencent.com/developer/article/2570282
- https://www.cnblogs.com/cqdba/p/15882389.html
- https://research.qianxin.com/archives/2414
---

# PostgreSQL JDBC 驱动远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nM04OzQRF90W4Tcu1a7sDXOqSUMJXecYFX8Osmh9hFEr4SDNHRTay2LbI_t7EB7WKHqeiXNyRrymcyCt3VE8EhEV6R6wlk7YHg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：PostgreSQL
- **收录日期**：2022-02-11
- **PoC 状态**：Not yet public

## 描述

pgjdbc 是官方的 PostgreSQL JDBC 驱动程序。近日，postgresql发布了新版pgjdbc版本，并披露了此前版本中的一起远程代码执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.h3c.com/cn/d_202207/1644521_30003_0.htm
- https://rivers.chaitin.cn/blog/cq9528p0lnechd244jdg
- https://avd.aliyun.com/detail?id=AVD-2022-21724
- http://www.bmth666.cn/2023/10/11/CVE-2022-21724-PostgreSQL-JDBC-Driver-RCE/index.html
- https://nvd.nist.gov/vuln/detail/CVE-2022-21724
- https://github.com/pgjdbc/pgjdbc/security/advisories/GHSA-v7wg-cpwc-24m4
- https://www.sentinelone.com/vulnerability-database/cve-2022-21724/
- https://cloud.tencent.com/developer/article/2570282
- https://www.cnblogs.com/cqdba/p/15882389.html
- https://research.qianxin.com/archives/2414
