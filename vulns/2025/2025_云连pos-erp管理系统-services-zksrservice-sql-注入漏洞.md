---
title: 云连POS-ERP管理系统 /services/ZksrService SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,AI
vendor: ''
product: 云连POS ERP管理系统
published: '2025-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zxIDZAUcLdPFH8zDkhB_kTVIcDiFt0bGmXNWZTW2c6G6nRpe-WOR7TvAXkzZ9NaeAQcI5ASrVPmMuhnpss8LsVjFdyILoXK-iw6-hzftv7LPhmlLBSfK
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%91%E8%BF%9EPOS-ERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%91%E8%BF%9EPOS-ERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FZksrService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3627337.html
- https://ddpoc.com/DVB-2024-8608.html
- http://download.csdn.net/blog/column/12845133/144531509
- https://github.com/Nriver/wy876-POC
- https://www.tutusec.com/1132.html
- https://axsec.blog.csdn.net/article/details/144531509
---

# 云连POS-ERP管理系统 /services/ZksrService SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zxIDZAUcLdPFH8zDkhB_kTVIcDiFt0bGmXNWZTW2c6G6nRpe-WOR7TvAXkzZ9NaeAQcI5ASrVPmMuhnpss8LsVjFdyILoXK-iw6-hzftv7LPhmlLBSfK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,AI
- **影响产品**：云连POS ERP管理系统
- **收录日期**：2025-05-23
- **PoC 状态**：Not yet public

## 描述

云连POS-ERP管理系统作为一种综合的管理软件，旨在为企业提供全面、高效的业务管理解决方案。基于云计算技术，集POS收银与ERP管理功能于一体的综合管理系统。它通过网络对企业的各类信息进行集中、统一和实时的管理，帮助企业实现销售、库存、财务等业务的全面数字化管理。系统具有用户友好的操作界面和简单直观的操作流程，使得用户可以快速上手并熟练使用。同时，系统还提供了多种数据导出方式，方便用户实时导出名类报表、销售数据、库存数据等，极大地提高了工作效率。云连POS-ERP管理系统 ZksrService 接口存在未授权SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%91%E8%BF%9EPOS-ERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%91%E8%BF%9EPOS-ERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FZksrService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3627337.html
- https://ddpoc.com/DVB-2024-8608.html
- http://download.csdn.net/blog/column/12845133/144531509
- https://github.com/Nriver/wy876-POC
- https://www.tutusec.com/1132.html
- https://axsec.blog.csdn.net/article/details/144531509
