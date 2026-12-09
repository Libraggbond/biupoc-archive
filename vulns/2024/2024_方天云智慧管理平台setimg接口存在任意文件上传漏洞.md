---
title: 方天云智慧管理平台setImg接口存在任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: ''
product: 方天云智慧管理平台
published: '2024-08-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VFGaSu4u07sJCQ0Wl4Odc6H_pHEJ3MAy7C3oD7wPIWaL6KA5Dn5HD9onYYWCyDUJFEfuaBdR65g7maBcpn1gkwWty642roDq1-YLnvEM7rRnCX4SLymKZ0MoJr4UsIaV
references: []
---

# 方天云智慧管理平台setImg接口存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VFGaSu4u07sJCQ0Wl4Odc6H_pHEJ3MAy7C3oD7wPIWaL6KA5Dn5HD9onYYWCyDUJFEfuaBdR65g7maBcpn1gkwWty642roDq1-YLnvEM7rRnCX4SLymKZ0MoJr4UsIaV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：方天云智慧管理平台
- **收录日期**：2024-08-10
- **PoC 状态**：Not yet public

## 描述

方天云智慧管理平台是方天公司旗下一枚智慧管理产品，由于在setimg.ashx.cs的后端文件中，对权限校验不足，因此导致攻击者可利用次漏洞上传恶意木马文件getshell。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
