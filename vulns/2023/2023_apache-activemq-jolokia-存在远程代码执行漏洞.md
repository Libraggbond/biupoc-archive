---
title: Apache ActiveMQ jolokia 存在远程代码执行漏洞
cve: ''
severity: 高危
type: 代码执行
vendor: apache
product: EMQ
published: '2023-12-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vOMDxK-9RzW3iqREb6jU423d2MklFHQ7jZ9pDAYiTsTojUszjuY6tbvTeracdkDVO4OwjO7bfsjNC_m7uZK1D9GIMsdkZlllG0ypPJfmZZfs
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=9950
---

# Apache ActiveMQ jolokia 存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vOMDxK-9RzW3iqREb6jU423d2MklFHQ7jZ9pDAYiTsTojUszjuY6tbvTeracdkDVO4OwjO7bfsjNC_m7uZK1D9GIMsdkZlllG0ypPJfmZZfs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：代码执行
- **影响产品**：EMQ
- **收录日期**：2023-12-01
- **PoC 状态**：Not yet public

## 描述

Apache ActiveMQ是美国阿帕奇（Apache）基金会的一套开源的消息中间件，它支持Java消息服务、集群、Spring Framework等。Apache ActiveMQ存在授权问题漏洞，该漏洞源于允许在Jolokia上通过身份验证的攻击者触发代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=9950
