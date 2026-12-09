---
title: Alibaba Nacos /users 权限绕过漏洞
cve: ''
severity: 高危
type: 权限绕过,两高一弱
vendor: alibaba
product: Alibaba Nacos
published: '2024-09-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5YdLu5Z2j3xMzTwPc9Yd7zdF8i7jRKS5lomAaAwy4f_AJxme9vYd8FjbbN_2t3vj_ZIXkdpT43uQ39pQn3yNvyLM
references: []
---

# Alibaba Nacos /users 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5YdLu5Z2j3xMzTwPc9Yd7zdF8i7jRKS5lomAaAwy4f_AJxme9vYd8FjbbN_2t3vj_ZIXkdpT43uQ39pQn3yNvyLM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：权限绕过,两高一弱
- **影响产品**：Alibaba Nacos
- **收录日期**：2024-09-27
- **PoC 状态**：Not yet public

## 描述

Nacos是一个易于使用的平台，专为动态服务发现和配置以及服务管理而设计。可以帮助您轻松构建云原生应用程序和微服务平台。Nacos 存在身份认证绕过漏洞，开源服务管理平台Nacos在默认配置下未对token.secret.key进行修改，导致远程攻击者可以绕过密钥认证进入后台，造成系统受控等后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
