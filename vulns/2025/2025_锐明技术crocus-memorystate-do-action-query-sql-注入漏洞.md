---
title: 锐明技术Crocus /MemoryState.do?Action=Query SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: ''
product: 锐明技术Crocus
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/stR3Wn6pW8GHmG9BTSmYlcxPl4IkHtO2EVQutHc0IAHJUPtaYcJlspmJp2pK3vTSh_X5xR1dgcgo4aUXfr69WuwY1gcDfD2WbyhOw56HHQ4I17C8T9pE1EF3Mw
references:
- https://avd.aliyun.com/detail?id=AVD-2025-11910
- https://www.gm7.org/archives/39429
- https://zone.ci/secarticles/wx/494787.html
- https://cve.imfht.com/detail/CVE-2025-11910
- https://vuldb.com/zh/vuln/328920
- https://cn-sec.com/archives/tag/crocus
---

# 锐明技术Crocus /MemoryState.do?Action=Query SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/stR3Wn6pW8GHmG9BTSmYlcxPl4IkHtO2EVQutHc0IAHJUPtaYcJlspmJp2pK3vTSh_X5xR1dgcgo4aUXfr69WuwY1gcDfD2WbyhOw56HHQ4I17C8T9pE1EF3Mw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：锐明技术Crocus
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

锐明技术作为一家专注于A!和视频技术的商用车智能物联(AI0T)解决方案提供商，Crocus系统是其核心产品之一。其MemoryState.do接口存在SQL注入漏洞。由于未对用户输入的MouldID参数进行有效过滤或参数化绑定，攻击者可通过构造恶意SQL语句进 行注入攻击。利用该漏洞，攻击者可以获取敏感数据库信息（如管理员密码、用户个人信息），在高权限场景下甚至可以向服务器写入木马程序，进一步获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-11910
- https://www.gm7.org/archives/39429
- https://zone.ci/secarticles/wx/494787.html
- https://cve.imfht.com/detail/CVE-2025-11910
- https://vuldb.com/zh/vuln/328920
- https://cn-sec.com/archives/tag/crocus
