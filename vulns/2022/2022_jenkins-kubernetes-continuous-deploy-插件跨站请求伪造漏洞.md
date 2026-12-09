---
title: Jenkins Kubernetes Continuous Deploy 插件跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: jenkins
product: Jenkins
published: '2022-03-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xaIRJiHaECNTLHPxKUNt6OyhG2W82KkVVMvR5V_PedzkfVVCbX-c5AyAgdQqIwXOzH-SSp8-DkVKXbaqd1tEr7lA1LdZdFm5PiOdo7Vrd9znwLzNFzZDKJRUMoXt5w
references:
- https://stack.chaitin.com/vuldb/detail/33a05e88-179c-44b0-b920-8bd4297f0bbb
---

# Jenkins Kubernetes Continuous Deploy 插件跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xaIRJiHaECNTLHPxKUNt6OyhG2W82KkVVMvR5V_PedzkfVVCbX-c5AyAgdQqIwXOzH-SSp8-DkVKXbaqd1tEr7lA1LdZdFm5PiOdo7Vrd9znwLzNFzZDKJRUMoXt5w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：Jenkins
- **收录日期**：2022-03-16
- **PoC 状态**：Not yet public

## 描述

Jenkins和Jenkins Plugin都是Jenkins开源的产品。Jenkins是一个应用软件。一个开源自动化服务器Jenkins提供了数百个插件来支持构建，部署和自动化任何项目。Jenkins Plugin是一个应用软件。 Jenkins Kubernetes Continuous Deploy 插件2.3.1及其之前版本存在跨站请求伪造漏洞，该漏洞源于插件缺少对于跨站请求伪造token的验证。攻击者使用特殊的凭据利用该漏洞连接到指定的SSH服务器，捕获存储在Jenkins中的凭据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/33a05e88-179c-44b0-b920-8bd4297f0bbb
