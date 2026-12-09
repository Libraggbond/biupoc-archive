---
title: Vmware Vcenter任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: vmware
product: Vmware Vcenter
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OMGaGTpTet7qEpRedN9ebYrLmcAZER4yLW6hM8OmlxRAE5CVcJZKjSX_8AkPrvmVbzXr1sJjJLlOdpcpCcljiZc
references:
- https://www.ddpoc.com/DVB-2021-2153.html
---

# Vmware Vcenter任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OMGaGTpTet7qEpRedN9ebYrLmcAZER4yLW6hM8OmlxRAE5CVcJZKjSX_8AkPrvmVbzXr1sJjJLlOdpcpCcljiZc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：Vmware Vcenter
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

VMware vCenter Server 提供了一个可伸缩，可扩展的平台，为虚拟化管理基础平台。VMware vCenter Server （以前称为VMware VirtualCenter），可集中管理 VMware vSphere 环境，与其他管理平台相比，极大地提高了 IT 管理员对虚拟环境的控制。在vCenter Web 服务的特定路径下，存在一个未经校验的外部可控参数，可直接传入任意文件路径并返回具体文件内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2153.html
