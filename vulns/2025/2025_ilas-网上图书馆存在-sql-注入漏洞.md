---
title: ilas 网上图书馆存在 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: ilas
published: '2025-03-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IXfq7Hheg0KxqCAOxliLaMqfr1tEOuCPq04ktdFEQBfma9_z65Jkds3b7LQ76Ul0C1KwvIxxw6yVY4rvdeMp1v6C11j05A
references:
- https://www.ddpoc.com/DVB-2025-8940.html
- https://www1.szu.edu.cn/nc/view.asp?id=199
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-07042
- https://avd.aliyun.com/detail?id=AVD-2021-902765
- https://qkl.seebug.org/vuldb/ssvid-90884
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-086973
- https://vulners.com/seebug/SSV:91544
- https://avd.aliyun.com/detail?id=AVD-2021-901699
- https://qkl.seebug.org/appdir/ILASIII
- https://zone.ci/aliyun/ali_nonvd/256592.html
---

# ilas 网上图书馆存在 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IXfq7Hheg0KxqCAOxliLaMqfr1tEOuCPq04ktdFEQBfma9_z65Jkds3b7LQ76Ul0C1KwvIxxw6yVY4rvdeMp1v6C11j05A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：ilas
- **收录日期**：2025-03-10
- **PoC 状态**：Not yet public

## 描述

ilas网上图书馆是一个基于ILAS系统的在线图书馆服务平台，用户可以通过该平台进行书目检索、续借图书等操作。该系统存在sql注入漏洞，攻击者可以利用该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8940.html
- https://www1.szu.edu.cn/nc/view.asp?id=199
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-07042
- https://avd.aliyun.com/detail?id=AVD-2021-902765
- https://qkl.seebug.org/vuldb/ssvid-90884
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-086973
- https://vulners.com/seebug/SSV:91544
- https://avd.aliyun.com/detail?id=AVD-2021-901699
- https://qkl.seebug.org/appdir/ILASIII
- https://zone.ci/aliyun/ali_nonvd/256592.html
