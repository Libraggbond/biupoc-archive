---
title: 协众OA checkLoginQrCode 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 协众OA
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SkciQX6fvcBaIgbuC-XUgQByquPTkDMZ6q7U9agIqs739bkhFATw66EKh9Gpo-H2kNn_nDDOxk-kGp4u2O_Km_z5b3ut5aDBsz8
references:
- https://github.com/hackoadmin/POC2/blob/main/%E5%8D%8F%E4%BC%97OA/%E5%8D%8F%E4%BC%97OA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3checkLoginQrCode%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
- https://www.ddpoc.com/DVB-2024-8585.html
- https://www.tutusec.com/1136.html
- https://cn-sec.com/archives/tag/checkloginqrcode
- https://blog.csdn.net/2202_75337448/article/details/144733516
- https://github.com/Nriver/wy876-POC
- https://6cloudtech.com/portal/article/index/id/1471.html
---

# 协众OA checkLoginQrCode 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SkciQX6fvcBaIgbuC-XUgQByquPTkDMZ6q7U9agIqs739bkhFATw66EKh9Gpo-H2kNn_nDDOxk-kGp4u2O_Km_z5b3ut5aDBsz8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：协众OA
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

协众OA是一款由广州协众软件科技有限公司开发的协同办公管理软件，旨在为各类企业和事业单位提供高效的办公解决方案。协众OA存在SQL注入漏洞，攻击者可通过该漏洞获取数据库敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/hackoadmin/POC2/blob/main/%E5%8D%8F%E4%BC%97OA/%E5%8D%8F%E4%BC%97OA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3checkLoginQrCode%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
- https://www.ddpoc.com/DVB-2024-8585.html
- https://www.tutusec.com/1136.html
- https://cn-sec.com/archives/tag/checkloginqrcode
- https://blog.csdn.net/2202_75337448/article/details/144733516
- https://github.com/Nriver/wy876-POC
- https://6cloudtech.com/portal/article/index/id/1471.html
