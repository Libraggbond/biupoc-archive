---
title: 佳会视频会议 /attachment 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: ''
product: 佳会视频会议
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4RAdOPbI1348anmSI2cJQBUwqSEMTf-RnnQxYIAnoweA25VUaJlO2SeYq2E14W-cUD6zsYiJwVYpAxVots3qVlidXTC-M7HwGnA
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AE/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AEattachment%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://blog.csdn.net/weixin_45790890/article/details/142219173
- https://cn-sec.com/archives/2763010.html
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- https://cn-sec.com/archives/2761748.html
---

# 佳会视频会议 /attachment 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4RAdOPbI1348anmSI2cJQBUwqSEMTf-RnnQxYIAnoweA25VUaJlO2SeYq2E14W-cUD6zsYiJwVYpAxVots3qVlidXTC-M7HwGnA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：佳会视频会议
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

佳会视频会议 attachment 接口处存在任意文件读取漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AE/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AEattachment%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://blog.csdn.net/weixin_45790890/article/details/142219173
- https://cn-sec.com/archives/2763010.html
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- https://cn-sec.com/archives/2761748.html
