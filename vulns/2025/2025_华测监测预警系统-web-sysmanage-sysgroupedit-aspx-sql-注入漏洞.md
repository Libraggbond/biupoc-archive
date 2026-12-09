---
title: 华测监测预警系统 /Web/SysManage/sysGroupEdit.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2025,AI
vendor: ''
product: 华测监测预警系统
published: '2025-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tu0FUFZgjoS1TPkcXLYVxKdsOGxb9nCNadfnCaabhqOH8kJiR4qa-qFQFPLhDrFTshLrJtAzolLB5Ri0RdS7TXFWl6PZWj82Ah-iEua-j4TlY416zTHqdev7DWbw3zLzTsESMO8
references:
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/25
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E5%8D%8E%E6%B5%8B%E7%9B%91%E6%B5%8B%E9%A2%84%E8%AD%A6%E7%B3%BB%E7%BB%9F/%E5%8D%8E%E6%B5%8B%E7%9B%91%E6%B5%8B%E9%A2%84%E8%AD%A6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3UserEdit.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://blog.csdn.net/LongL_GuYu/article/details/139956331
- https://cn-sec.com/archives/2896421.html
- https://vip.bdziyi.com/11002/
- https://cn-sec.com/archives/2875728.html
---

# 华测监测预警系统 /Web/SysManage/sysGroupEdit.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tu0FUFZgjoS1TPkcXLYVxKdsOGxb9nCNadfnCaabhqOH8kJiR4qa-qFQFPLhDrFTshLrJtAzolLB5Ri0RdS7TXFWl6PZWj82Ah-iEua-j4TlY416zTHqdev7DWbw3zLzTsESMO8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2025,AI
- **影响产品**：华测监测预警系统
- **收录日期**：2025-07-02
- **PoC 状态**：Not yet public

## 描述

华测监测预警系统是一款用于环境监测和预警的综合管理平台，提供实时监测、数据分析和预警功能。系统的 /Web/SysManage/sysGroupEdit.aspx 接口存在 SQL 注入漏洞，攻击者可以通过构造恶意参数 id 触发注入，导致数据库信息泄露或控制。该漏洞危害程度高，可能导致敏感数据泄露或系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/25
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E5%8D%8E%E6%B5%8B%E7%9B%91%E6%B5%8B%E9%A2%84%E8%AD%A6%E7%B3%BB%E7%BB%9F/%E5%8D%8E%E6%B5%8B%E7%9B%91%E6%B5%8B%E9%A2%84%E8%AD%A6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3UserEdit.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://blog.csdn.net/LongL_GuYu/article/details/139956331
- https://cn-sec.com/archives/2896421.html
- https://vip.bdziyi.com/11002/
- https://cn-sec.com/archives/2875728.html
