---
title: KubeEdge 资源管理错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: KubeEdge
published: '2022-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-_BaPONJTXFiTVVISclq5RZBmV83vbrF6EouCLUi281qeXtnZHfZg-kZO_3iJa8CPomgnyGJiViexUdL
references:
- https://stack.chaitin.com/vuldb/detail/6ad12d33-9388-482f-b418-56c40ee146d6
---

# KubeEdge 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-_BaPONJTXFiTVVISclq5RZBmV83vbrF6EouCLUi281qeXtnZHfZg-kZO_3iJa8CPomgnyGJiViexUdL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：KubeEdge
- **收录日期**：2022-07-12
- **PoC 状态**：Not yet public

## 描述

KubeEdge是KubeEdge开源的一个 Kubernetes 原生边缘计算框架。基于 Kubernetes 构建，并将本机容器化应用编排和设备管理扩展到边缘主机。 KubeEdge 1.11.1之前版本、1.10.2之前版本 和 1.9.4之前版本存在资源管理错误漏洞，该漏洞源于如果向其发送包含非常大 Body 的 HTTP 请求，边缘侧的 ServiceBus 服务器可能容易受到 DoS 攻击，攻击者利用该漏洞可以发送大消息来耗尽内存并导致 DoS。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/6ad12d33-9388-482f-b418-56c40ee146d6
