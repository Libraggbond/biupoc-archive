---
title: Jenkins Kubernetes Continuous Deploy Plugin 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: jenkins
product: Jenkins
published: '2022-03-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pderioPupANi4e6MnNqV0R85PN4cj99cLo0bKIhQooQg34FiXUqWYZECvrOiHHQMK4Jwd3rXAeTrDSoTG65bMEpLqyBhbVNwcSdaytY4ZPfWAush2-DR
references:
- https://stack.chaitin.com/vuldb/detail/416f0d25-a7b4-4c24-b8db-418f852c0463
---

# Jenkins Kubernetes Continuous Deploy Plugin 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pderioPupANi4e6MnNqV0R85PN4cj99cLo0bKIhQooQg34FiXUqWYZECvrOiHHQMK4Jwd3rXAeTrDSoTG65bMEpLqyBhbVNwcSdaytY4ZPfWAush2-DR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Jenkins
- **收录日期**：2022-03-16
- **PoC 状态**：Not yet public

## 描述

Jenkins和Jenkins Plugin都是Jenkins开源的产品。Jenkins是一个应用软件。一个开源自动化服务器Jenkins提供了数百个插件来支持构建，部署和自动化任何项目。Jenkins Plugin是一个应用软件。 Jenkins Kubernetes Continuous Deploy Plugin 存在路径遍历漏洞，该漏洞源于 Kubernetes Continuous Deploy Plugin 允许具有 Credentials/Create 或 Credentials/Update 权限的用户读取 Jenkins 控制器上的任意文件。该漏洞影响以下组件：Kubernetes Continuous Deploy Plugin 2.3.1 及之前版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/416f0d25-a7b4-4c24-b8db-418f852c0463
