---
title: 赛诸葛数字化智能中台系统 /login SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 赛诸葛
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QenjsrCTwHNEvUaI3usaxxHGVUQ8AI6RPj3mKJaeyOQSn1bpweMynaLEeVG7g01upldhNut8WA5IZQVOyyTcQ4YdiJybtS1gPp3d23X5N2sXk8RF9i6p
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%9B%E8%AF%B8%E8%91%9B/%E8%B5%9B%E8%AF%B8%E8%91%9B%E6%95%B0%E5%AD%97%E5%8C%96%E6%99%BA%E8%83%BD%E4%B8%AD%E5%8F%B0%E7%B3%BB%E7%BB%9Flogin%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3709824.html
- https://www.ddpoc.com/DVB-2024-8650.html
- https://www.tutusec.com/1173.html
- https://cn-sec.com/archives/3608879.html
- https://download.csdn.net/blog/column/12739731/144743871
- https://blog.csdn.net/qq_41904294/article/details/144730910
---

# 赛诸葛数字化智能中台系统 /login SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QenjsrCTwHNEvUaI3usaxxHGVUQ8AI6RPj3mKJaeyOQSn1bpweMynaLEeVG7g01upldhNut8WA5IZQVOyyTcQ4YdiJybtS1gPp3d23X5N2sXk8RF9i6p) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：赛诸葛
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

赛诸葛数字化智能中台系统是一款为企业级客户提供数智化转型升级的软件产品，旨在帮助企业实现推广、销售到服务、管理全链条的打通，形成一体化闭环式服务。系统以赛诸葛平台为基础，涵盖了CRM（客户关系管理）、SCRM（社会化客户关系管理）、ERP（企业资源计划）、OA（办公自动化）、BI（商业智能）、MES（制造执行系统）等一系列产品。这些产品包含但不限于广告、获客、销售、客户、订单、生产、库存、合同、财务、审批、人事、培训等管理运营工具和技术服务。系统的 /login 登录接口存在SQL注入漏洞，攻击者可以通过该漏洞获取数据库中的敏感信息（如管理员密码、用户个人信息），甚至在高权限情况下向服务器写入木马，进一步获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%9B%E8%AF%B8%E8%91%9B/%E8%B5%9B%E8%AF%B8%E8%91%9B%E6%95%B0%E5%AD%97%E5%8C%96%E6%99%BA%E8%83%BD%E4%B8%AD%E5%8F%B0%E7%B3%BB%E7%BB%9Flogin%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3709824.html
- https://www.ddpoc.com/DVB-2024-8650.html
- https://www.tutusec.com/1173.html
- https://cn-sec.com/archives/3608879.html
- https://download.csdn.net/blog/column/12739731/144743871
- https://blog.csdn.net/qq_41904294/article/details/144730910
