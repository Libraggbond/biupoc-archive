---
title: Redis hyperloglog 远程代码执行漏洞
cve: ''
severity: 高危
type: 越界访问
vendor: redis
product: Redis
published: '2025-07-08 14:00:55'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_YA73GFRO_URVsOSQOeLBI2aMXAXo3UcfuLNsRVvIaaVeddwosGrLvT1IXpEvrB0kdBVmdE8a2ySq6CxxIsMfFisjg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-32023
- https://www.cnblogs.com/Zephyr07/articles/18974358
- https://cloud.tencent.com/developer/article/2627458
- https://github.com/LordBheem/CVE-2025-32023
- https://www.exploit-db.com/exploits/52477
- https://github.com/redis/redis/security/advisories/GHSA-rp2m-q4j6-gr43
- https://avd.aliyun.com/product?prod=redis
- https://medium.com/@ekmgoorloutz26085/critical-rce-vulnerability-in-redis-hyperloglog-cve-2025-32023-d2cbde2a8ec0
- https://www.sentinelone.com/vulnerability-database/cve-2025-32023/
---

# Redis hyperloglog 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_YA73GFRO_URVsOSQOeLBI2aMXAXo3UcfuLNsRVvIaaVeddwosGrLvT1IXpEvrB0kdBVmdE8a2ySq6CxxIsMfFisjg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：越界访问
- **影响产品**：Redis
- **收录日期**：2025-07-08 14:00:55
- **PoC 状态**：Not yet public

## 描述

Redis 的 HyperLogLog（HLL）相关命令存在一个越界写入漏洞。经过身份验证的攻击者可通过构造特定的恶意字符串，在 HyperLogLog 操作中触发堆栈或堆内存的越界写入。由于内存破坏可能被进一步利用，此漏洞最终可能导致远程代码执行（RCE）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-32023
- https://www.cnblogs.com/Zephyr07/articles/18974358
- https://cloud.tencent.com/developer/article/2627458
- https://github.com/LordBheem/CVE-2025-32023
- https://www.exploit-db.com/exploits/52477
- https://github.com/redis/redis/security/advisories/GHSA-rp2m-q4j6-gr43
- https://avd.aliyun.com/product?prod=redis
- https://medium.com/@ekmgoorloutz26085/critical-rce-vulnerability-in-redis-hyperloglog-cve-2025-32023-d2cbde2a8ec0
- https://www.sentinelone.com/vulnerability-database/cve-2025-32023/
