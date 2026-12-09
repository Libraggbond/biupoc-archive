---
title: 虚拟仿真实验室系统 FileUploadServlet 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: 虚拟仿真实验室系统
published: '2024-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UaPiJrqjo4PsDcL3c6hYZlgouHy5fSJHxlafqPOLsExpe-Rk4h-hTaADM0SfdbKXsuSsKEAhpAb8sb5gtGmRBmHkB310GZhFt3RrYcByMfQe2a2yfcZ37HJzrffu91nGog
references: []
---

# 虚拟仿真实验室系统 FileUploadServlet 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UaPiJrqjo4PsDcL3c6hYZlgouHy5fSJHxlafqPOLsExpe-Rk4h-hTaADM0SfdbKXsuSsKEAhpAb8sb5gtGmRBmHkB310GZhFt3RrYcByMfQe2a2yfcZ37HJzrffu91nGog) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：虚拟仿真实验室系统
- **收录日期**：2024-07-22
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
