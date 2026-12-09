---
title: 海信智能公交企业管理系统 /YZSoft/Forms/XForm/BM/MaintainComManagement/AdjustWorkHours.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: ''
product: 海信智能公交企业管理系统
published: '2025-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/--lzxHtHTV3dJWJ84rloL7h9X5EOBd8cTAXa2vbgVn885TGoTPpYWxubC5TXYjSHna2XVnIo1jp4JaWP3lSz9X6p-lO4wORFGC9BZ9e0_aQmS5xxRQ6HhNAvr-KCQT-vvjxirwWCV_Ju9GxbDb9UaeIurSd7fWVo4fKfw5NYwPK4bzS9QBVBQgLfZH6Q-jWV
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E4%BF%A1/%E6%B5%B7%E4%BF%A1%E6%99%BA%E8%83%BD%E5%85%AC%E4%BA%A4%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FAdjustWorkHours.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3486297.html
- https://www.aqtd.com/nd.jsp?id=7976
- https://cn-sec.com/archives/3440560.html
- https://www.ddpoc.com/DVB-2024-8494.html
- https://www.ddpoc.com/DVB-2024-8449.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E4%BF%A1/%E6%B5%B7%E4%BF%A1%E6%99%BA%E8%83%BD%E5%85%AC%E4%BA%A4%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FOrgInfoMng.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 海信智能公交企业管理系统 /YZSoft/Forms/XForm/BM/MaintainComManagement/AdjustWorkHours.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/--lzxHtHTV3dJWJ84rloL7h9X5EOBd8cTAXa2vbgVn885TGoTPpYWxubC5TXYjSHna2XVnIo1jp4JaWP3lSz9X6p-lO4wORFGC9BZ9e0_aQmS5xxRQ6HhNAvr-KCQT-vvjxirwWCV_Ju9GxbDb9UaeIurSd7fWVo4fKfw5NYwPK4bzS9QBVBQgLfZH6Q-jWV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：海信智能公交企业管理系统
- **收录日期**：2025-07-22
- **PoC 状态**：Not yet public

## 描述

海信智能公交企业管理系统是一款用于公交企业管理的智能化系统，提供高效的企业运营管理功能。系统的 AdjustWorkHours 接口存在 SQL 注入漏洞，攻击者可以通过该漏洞注入恶意 SQL 语句，获取数据库中的敏感信息或对数据库进行未授权操作，导致系统数据泄露或破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E4%BF%A1/%E6%B5%B7%E4%BF%A1%E6%99%BA%E8%83%BD%E5%85%AC%E4%BA%A4%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FAdjustWorkHours.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3486297.html
- https://www.aqtd.com/nd.jsp?id=7976
- https://cn-sec.com/archives/3440560.html
- https://www.ddpoc.com/DVB-2024-8494.html
- https://www.ddpoc.com/DVB-2024-8449.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E4%BF%A1/%E6%B5%B7%E4%BF%A1%E6%99%BA%E8%83%BD%E5%85%AC%E4%BA%A4%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FOrgInfoMng.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
