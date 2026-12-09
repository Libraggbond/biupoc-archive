---
title: Windows Server NPS 服务远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2023-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RlUA1qRHgTyAmpPBeeK06B0rcJF6xkP_WuxcFQHez_89wyKfNhdXBWYR33z8kBtg5kvnd2pF2CIY3pCv1JPtYxTkmkdJm4-ZUGPQOQ
references:
- https://zhuanlan.zhihu.com/p/651636540
- https://www.sohu.com/a/713998995_121124359
- https://juejin.cn/post/7269966434125627429
- https://zhi.oscs1024.com/4899.html
- https://www.oscs1024.com/hd/MPS-56ge-38z4
- https://www.jiabailisofa.com/info/tzgg_info/8898.html
- https://directaccess.richardhicks.com/2023/02/16/always-on-vpn-nps-and-peap-vulnerabilities/
- https://www.sentinelone.com/vulnerability-database/cve-2023-21689/
---

# Windows Server NPS 服务远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RlUA1qRHgTyAmpPBeeK06B0rcJF6xkP_WuxcFQHez_89wyKfNhdXBWYR33z8kBtg5kvnd2pF2CIY3pCv1JPtYxTkmkdJm4-ZUGPQOQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2023-08-21
- **PoC 状态**：Not yet public

## 描述

该漏洞是主要针对域控服务器进行攻击的，漏洞针对的 NPS 服务一般只有域控集权等认证服务器才会主动配置，只要进行了相关配置就可以利用该漏洞进行 RCE。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/651636540
- https://www.sohu.com/a/713998995_121124359
- https://juejin.cn/post/7269966434125627429
- https://zhi.oscs1024.com/4899.html
- https://www.oscs1024.com/hd/MPS-56ge-38z4
- https://www.jiabailisofa.com/info/tzgg_info/8898.html
- https://directaccess.richardhicks.com/2023/02/16/always-on-vpn-nps-and-peap-vulnerabilities/
- https://www.sentinelone.com/vulnerability-database/cve-2023-21689/
