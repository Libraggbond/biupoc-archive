---
title: Ceph /api/auth 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令,AI,两高一弱2025
vendor: ''
product: Ceph
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FpWnklcmqhJdMAnnV61O7R-1WYCUVYqvMF9jsDf3Tv-nKFdo5JPofrDfRkijAyxlatY4ZDp5sVmnWrkV
references:
- https://docs.ceph.com/en/latest/mgr/ceph_api/
- https://www.sentinelone.com/vulnerability-database/cve-2020-1716/
- https://docs.ceph.com/en/reef/security/cves/
- https://app.opencve.io/cve/?vendor=ceph&product=ceph
- https://www.ibm.com/docs/zh/storage-ceph/8.1.0?topic=api-enabling-securing-ceph-module
- https://github.com/clyso/ceph-api
---

# Ceph /api/auth 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FpWnklcmqhJdMAnnV61O7R-1WYCUVYqvMF9jsDf3Tv-nKFdo5JPofrDfRkijAyxlatY4ZDp5sVmnWrkV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令,AI,两高一弱2025
- **影响产品**：Ceph
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

Ceph 是一个分布式存储系统，广泛应用于云计算和大数据领域。该漏洞存在于 Ceph 的 /api/auth 接口中，默认用户名和密码为 "admin"，攻击者可以利用默认口令登录系统，获取管理权限，进而可能导致数据泄露、篡改或系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://docs.ceph.com/en/latest/mgr/ceph_api/
- https://www.sentinelone.com/vulnerability-database/cve-2020-1716/
- https://docs.ceph.com/en/reef/security/cves/
- https://app.opencve.io/cve/?vendor=ceph&product=ceph
- https://www.ibm.com/docs/zh/storage-ceph/8.1.0?topic=api-enabling-securing-ceph-module
- https://github.com/clyso/ceph-api
