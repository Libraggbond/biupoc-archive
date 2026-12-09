---
title: 百傲瑞达安防系统Shiro反序列化
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: apache
product: 百傲瑞达安防系统Shiro
published: '2021-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yeApdCcDTMp5f_aeZ8iLkTGalH3TXK5vkzhmGbP_gjyiCJ180Z6VVX-qgPMgThg3ZaHCRpwr9_ksCDlyBIMLEvN4A8g
references:
- https://www.ddpoc.com/DVB-2021-2571.html
---

# 百傲瑞达安防系统Shiro反序列化

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yeApdCcDTMp5f_aeZ8iLkTGalH3TXK5vkzhmGbP_gjyiCJ180Z6VVX-qgPMgThg3ZaHCRpwr9_ksCDlyBIMLEvN4A8g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：百傲瑞达安防系统Shiro
- **收录日期**：2021-07-07
- **PoC 状态**：Not yet public

## 描述

百傲瑞达是基于生物识别技术打造的一站式安防软件服务平台，平台涵盖人事管理、门禁管理、梯控管理、访客管理、视频联动、系统设置等模块.百傲瑞达存在通用Shiro反序列化漏洞，导致攻击者可以构造恶意数据造成反序列化的RCE漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2571.html
