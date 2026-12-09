---
title: JumpServer未授权访问命令执行漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: fit2cloud
product: JumpServer
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0gUnJ7mrLo7vxKMUtqSCMKrRsOMOBlnvka4sKS3UMwqKBdO8s-pcrRaq7xfNhI21dYroD-tKiZNtgz62OuWezH3y-YVlIw
references:
- https://stack.chaitin.com/vuldb/detail/e734c509-d206-409d-a7b3-a4b5480985eb
---

# JumpServer未授权访问命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0gUnJ7mrLo7vxKMUtqSCMKrRsOMOBlnvka4sKS3UMwqKBdO8s-pcrRaq7xfNhI21dYroD-tKiZNtgz62OuWezH3y-YVlIw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：JumpServer
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

JumpServer 是全球首款完全开源的堡垒机, 使用 GNU GPL v2.0 开源协议, 是符合 4A 的专业运维审计系统。JumpServer 使用 Python / Django 进行开发, 采纳分布式架构, 支持多机房跨区域部署, 中心节点提供 API, 各机房部署登录节点, 可横向扩展、无并发访问限制。JumpServer 存在一处未授权访问命令执行漏洞，攻击者可以借助此漏洞获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/e734c509-d206-409d-a7b3-a4b5480985eb
