---
title: VMware vCenter Server json-rpc 敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: vmware
product: VMware vCenter Server
published: '2021-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6HBTfS9yPXIBi_ivKWzhH6b-SptTToq3O5OjoGO4SrAlQraC9wFhFs9J8WNp6Q381DOuENNHXyjC6mFB4N-Z3j7PPXa2Yc80Cg
references:
- https://stack.chaitin.com/vuldb/detail/1be0d1df-c824-4314-9255-5b731db904c3
---

# VMware vCenter Server json-rpc 敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6HBTfS9yPXIBi_ivKWzhH6b-SptTToq3O5OjoGO4SrAlQraC9wFhFs9J8WNp6Q381DOuENNHXyjC6mFB4N-Z3j7PPXa2Yc80Cg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：VMware vCenter Server
- **收录日期**：2021-09-23
- **PoC 状态**：Not yet public

## 描述

VMware vCenter Server是美国威睿（VMware）公司的一套服务器和虚拟化管理软件。该软件提供了一个用于管理VMware vSphere环境的集中式平台，可自动实施和交付虚拟基础架构。 VMware vCenter Server 存在信息泄露漏洞，该漏洞源于VAPI (vCenter API)服务输出数据过多。访问端口443 TCP的远程攻击者可利用该漏洞获得对系统敏感信息的未授权访问。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/1be0d1df-c824-4314-9255-5b731db904c3
