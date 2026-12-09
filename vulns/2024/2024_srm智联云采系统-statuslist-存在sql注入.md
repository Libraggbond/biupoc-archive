---
title: SRM智联云采系统 statusList 存在sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SRM智联云采系统
published: '2024-11-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f9F8M7P8pbkSMb4gml36FDrMI6vzAI3XXbk0ymnKzYVvxn-ARz6xMzzjM8eqdvLgwvAkKY0WUQuYOCHf4nl7BD10Yi4tdPlmbXe8
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/SRM%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87%E7%B3%BB%E7%BB%9FstatusList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859196222999150593
- https://www.ddpoc.com/DVB-2024-8481.html
- https://cn-sec.com/archives/3414630.html
- https://blog.csdn.net/mashiro_hibiki/article/details/144032790
---

# SRM智联云采系统 statusList 存在sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f9F8M7P8pbkSMb4gml36FDrMI6vzAI3XXbk0ymnKzYVvxn-ARz6xMzzjM8eqdvLgwvAkKY0WUQuYOCHf4nl7BD10Yi4tdPlmbXe8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SRM智联云采系统
- **收录日期**：2024-11-20
- **PoC 状态**：Not yet public

## 描述

智联云采是一款针对企业供应链管理难题及智能化转型升级需求而设计的解决方案，针对企业供应链管理难题，及智能化转型升级需求，智联云采依托人工智能、物联网、大数据、云等技术，通过软硬件系统化方案，帮助企业实现供应商关系管理和采购线上化、移动化、智能化，提升采购和协同效率，进而规避供需风险，强化供应链整合能力，构建企业利益共同体。该漏洞可以进行SQL注入，执行任何数据库命令，获取敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%99%BA%E4%BA%92%E8%81%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/SRM%E6%99%BA%E8%81%94%E4%BA%91%E9%87%87%E7%B3%BB%E7%BB%9FstatusList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859196222999150593
- https://www.ddpoc.com/DVB-2024-8481.html
- https://cn-sec.com/archives/3414630.html
- https://blog.csdn.net/mashiro_hibiki/article/details/144032790
