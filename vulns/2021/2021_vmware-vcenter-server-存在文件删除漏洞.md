---
title: VMware vCenter Server 存在文件删除漏洞
cve: ''
severity: 高危
type: 文件删除
vendor: vmware
product: VMware vCenter Server
published: '2021-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uGQyDKdD5Q08xEsDsr80uOPrswyLjcYkuyV4kn2wT-EObd7K9sNeuz23hYby3r7AYPelyA1YVWs1O6e_7BLHSGUPbBbCTqA
references:
- https://stack.chaitin.com/vuldb/detail/ead8368a-7148-4216-9a87-edada85fa6ed
---

# VMware vCenter Server 存在文件删除漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uGQyDKdD5Q08xEsDsr80uOPrswyLjcYkuyV4kn2wT-EObd7K9sNeuz23hYby3r7AYPelyA1YVWs1O6e_7BLHSGUPbBbCTqA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件删除
- **影响产品**：VMware vCenter Server
- **收录日期**：2021-09-23
- **PoC 状态**：Not yet public

## 描述

Vmware VMware vCenter Server是美国威睿（Vmware）公司的一套服务器和虚拟化管理软件。该软件提供了一个用于管理VMware vSphere环境的集中式平台，可自动实施和交付虚拟基础架构。 VMware vCenter Server 存在权限许可和访问控制问题漏洞，该漏洞源于VMware vSphere生命周期管理器插件的安全限制不当。未经身份验证的远程攻击者可利用该漏洞向端口9087发送一个特殊的请求，并删除非关键文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/ead8368a-7148-4216-9a87-edada85fa6ed
