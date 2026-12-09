---
title: 网康 NS-ASG-任意文件下载
cve: ''
severity: 高危
type: 任意文件下载
vendor: 网康
product: 网康NS-ASG
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3kBwUFiUPN-Kc-RQSciTAeFcGetnLMuerxY0xMQliu7yti8dEKPUAMdnT1z4LmN_1fXIkEJCUAPApnU
references:
- https://www.ddpoc.com/DVB-2021-1611.html
---

# 网康 NS-ASG-任意文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3kBwUFiUPN-Kc-RQSciTAeFcGetnLMuerxY0xMQliu7yti8dEKPUAMdnT1z4LmN_1fXIkEJCUAPApnU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件下载
- **影响产品**：网康NS-ASG
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】网康 NS-ASG 【漏洞描述】代码实现了将文件下载到客户端，但是如果没有对传入的参数进行过滤，就可以实现下载服务任何文件，产生任意文件下载漏洞。比如下载数据库配置文件，可以导致黑客顺利进入数据库或者系统的敏感信息。导致网站或者服务器沦陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1611.html
