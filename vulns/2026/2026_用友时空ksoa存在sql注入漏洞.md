---
title: 用友时空KSOA存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: ''
published: '2026-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vGUpCLg6IY7hmK-4zAMRJMUmfqPkV7R4GKZVVSgSEX1Ojo0ZKRwHYDF5RxhPakYsvKQN08xJsSQMuSppEpyfKw
references:
- https://www.ddpoc.com/DVB-2026-11760.html
---

# 用友时空KSOA存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vGUpCLg6IY7hmK-4zAMRJMUmfqPkV7R4GKZVVSgSEX1Ojo0ZKRwHYDF5RxhPakYsvKQN08xJsSQMuSppEpyfKw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **收录日期**：2026-09-11
- **PoC 状态**：Not yet public

## 描述

它允许攻击者通过在Web表单提交、URL查询字符串或页面请求中插入恶意SQL命令，来欺骗服务器执行非预期的数据库查询或命令。这种漏洞存在于Web应用程序中，尤其是那些未能对用户输入进行严格验证和过滤的应用程序。攻击者利用SQL注入可以绕过认证机制，获取敏感信息，甚至完全控制受影响的数据库和相关的后端系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11760.html
