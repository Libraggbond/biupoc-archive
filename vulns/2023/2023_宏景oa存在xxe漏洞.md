---
title: 宏景oa存在xxe漏洞
cve: ''
severity: 中危
type: XML注入
vendor: 宏景
product: 宏景oa
published: '2023-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vFjXBC-OMBqocX8WELVcvJ3jaIP8LUaqSSLTtbW2NJQqYWvOQUeRlEFyw3tXW_kGpHI
references:
- https://www.ddpoc.com/DVB-2023-5108.html
---

# 宏景oa存在xxe漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vFjXBC-OMBqocX8WELVcvJ3jaIP8LUaqSSLTtbW2NJQqYWvOQUeRlEFyw3tXW_kGpHI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XML注入
- **影响产品**：宏景oa
- **收录日期**：2023-09-11
- **PoC 状态**：Not yet public

## 描述

宏景OA是一款办公自动化软件，主要用于企业内部的办公流程管理和信息协同。它提供了多种功能模块，包括组织架构管理、人事管理、日程管理、公文管理、协同办公、项目管理等，可以帮助企业提高工作效率、加强信息共享和协作.宏景oa存在xxe，攻击者通过在XML文档中插入恶意实体引用来读取本地文件系统上的敏感数据，执行远程请求或进行拒绝服务攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5108.html
