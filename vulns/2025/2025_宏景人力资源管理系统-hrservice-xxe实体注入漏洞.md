---
title: 宏景人力资源管理系统 HrService XXE实体注入漏洞
cve: ''
severity: 中危
type: XXE
vendor: 宏景
product: 宏景人力资源管理系统
published: '2025-06-09 15:28:06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KyVas8tECFTeRfIMthebEJ9O_ObR2-Gp00LyHEX5KzSIZPoK8cr_Au5UX4rdYL8JI-ycc0p6xISxb4rEkfp3eBXRBcszJcwAbZlyslOkr9qwxElHfIWYqtQ
references:
- https://www.ddpoc.com/DVB-2023-5108.html
- https://cn-sec.com/archives/1001030.html
- https://github.com/YuSec2021/GeneralPOC
- https://avd.aliyun.com/detail?id=AVD-2025-1793842
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-91433
- https://stack.chaitin.com/techblog/detail/89
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://github.com/eeeeeeeeee-code/POC
- https://gitea.com/Run0nceEx/POC
- https://www.secrss.com/articles/54590
---

# 宏景人力资源管理系统 HrService XXE实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KyVas8tECFTeRfIMthebEJ9O_ObR2-Gp00LyHEX5KzSIZPoK8cr_Au5UX4rdYL8JI-ycc0p6xISxb4rEkfp3eBXRBcszJcwAbZlyslOkr9qwxElHfIWYqtQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：宏景人力资源管理系统
- **收录日期**：2025-06-09 15:28:06
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5108.html
- https://cn-sec.com/archives/1001030.html
- https://github.com/YuSec2021/GeneralPOC
- https://avd.aliyun.com/detail?id=AVD-2025-1793842
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-91433
- https://stack.chaitin.com/techblog/detail/89
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://github.com/eeeeeeeeee-code/POC
- https://gitea.com/Run0nceEx/POC
- https://www.secrss.com/articles/54590
