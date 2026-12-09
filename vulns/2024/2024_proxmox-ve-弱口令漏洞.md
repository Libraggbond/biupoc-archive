---
title: Proxmox VE 弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: ''
product: Proxmox VE
published: '2024-05-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/w5ec81SUIET206ViT2aanJY8p5euKMeiFvsDy7CBmYtJwFqiAMqhNhJMS6mN2MnromjU
references:
- https://stack.chaitin.com/vuldb/detail/af1c18f3-2fb4-4210-9680-022542f2ac56
---

# Proxmox VE 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w5ec81SUIET206ViT2aanJY8p5euKMeiFvsDy7CBmYtJwFqiAMqhNhJMS6mN2MnromjU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：Proxmox VE
- **收录日期**：2024-05-06
- **PoC 状态**：Not yet public

## 描述

Proxmox VE是一个企业级虚拟化平台，该平台集成了基于内核的虚拟机管理程序（KVM）和基于Linux容器（LXC）这两种虚拟化技术，同时还集成了软件定义存储和虚拟网络功能。借助Web的管理界面工具，可以轻松地管理和配置虚拟机、容器、高可用性集群、软件定义存储、虚拟网络以及备份等。当系统存在弱口令漏洞时，攻击者可通过该口令获取该平台的系统权限，从而控制其中虚拟化的设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/af1c18f3-2fb4-4210-9680-022542f2ac56
