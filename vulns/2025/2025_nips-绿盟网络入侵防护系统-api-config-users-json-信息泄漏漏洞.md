---
title: NIPS 绿盟网络入侵防护系统 /api/config/users.json 信息泄漏漏洞
cve: ''
severity: 高危
type: 信息泄露,AI,HW-2025
vendor: 绿盟
product: NIPS绿盟网络入侵防护系统
published: '2025-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2eKilE7zJCGC6WBQ6xWhgsg0mgQfW6LWk80RooXpuVnV-ybN8gGGkvuJ5jcOsm9FdQK7PmGaQcJdzVARjgrNdW_bw_HM5B129eQb38tk4w4wTwvQlzG7qauNMUcnhPUxtKU5YUHuv2k
references:
- https://www.cnblogs.com/gloves7/p/18964790
- https://avd.aliyun.com/detail?id=AVD-2025-1797251
- https://ddpoc.com/DVB-2025-9421.html
- https://nosec.org/m/share/5887.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# NIPS 绿盟网络入侵防护系统 /api/config/users.json 信息泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2eKilE7zJCGC6WBQ6xWhgsg0mgQfW6LWk80RooXpuVnV-ybN8gGGkvuJ5jcOsm9FdQK7PmGaQcJdzVARjgrNdW_bw_HM5B129eQb38tk4w4wTwvQlzG7qauNMUcnhPUxtKU5YUHuv2k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露,AI,HW-2025
- **影响产品**：NIPS绿盟网络入侵防护系统
- **收录日期**：2025-07-02
- **PoC 状态**：Not yet public

## 描述

绿盟网络入侵防护系统存在一个敏感信息泄漏漏洞，攻击者可以通过未授权访问/api/config/users.json接口获取敏感信息，如用户账户数据等，可能导致进一步的攻击行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/gloves7/p/18964790
- https://avd.aliyun.com/detail?id=AVD-2025-1797251
- https://ddpoc.com/DVB-2025-9421.html
- https://nosec.org/m/share/5887.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
