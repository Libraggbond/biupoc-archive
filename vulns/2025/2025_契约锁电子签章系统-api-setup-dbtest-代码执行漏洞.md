---
title: 契约锁电子签章系统 /api/setup/dbtest 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: 契约锁电子签章系统
published: '2025-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UD7hi1_LUx8FwMeOA22mAngRbQBGdom5Tirr9z-vgpryVQODLL7f6sYXb3X6px6CEkjcbzF1fz2E28NOTgYJfUn_anpU7-7eW2aIzo0pb9B8KJXJaoDmfyc3zw
references:
- https://cn-sec.com/archives/4179187.html
- https://le1a.github.io/article/20f7c031-1dd6-80e5-9c91-c325793a6c0e
- https://www.secevery.com/toBugList?page=39
- https://cn-sec.com/archives/tag/%E5%A5%91%E7%BA%A6%E9%94%81
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/books/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E7%B3%BB%E7%BB%9F%20dbtest%20RCE%E7%AE%80%E5%8D%95%E5%88%86%E6%9E%90.html
- https://github.com/zan8in/afrog/releases
---

# 契约锁电子签章系统 /api/setup/dbtest 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UD7hi1_LUx8FwMeOA22mAngRbQBGdom5Tirr9z-vgpryVQODLL7f6sYXb3X6px6CEkjcbzF1fz2E28NOTgYJfUn_anpU7-7eW2aIzo0pb9B8KJXJaoDmfyc3zw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：契约锁电子签章系统
- **收录日期**：2025-06-20
- **PoC 状态**：Not yet public

## 描述

契约锁电子签章系统是一个提供电子签章及印章管控的平台，其电子文件具有与纸质文件同等的法律效力。该系统的管理控制台存在未授权JDBC注入漏洞，攻击者可通过构造恶意数据库连接参数在dbtest接口触发远程代码执行。此漏洞可导致攻击者完全控制服务器、窃取敏感数据或破坏业务系统，鉴于其利用难度低且危害严重，建议企业立即应用官方补丁并按照安全最佳实践进行配置。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4179187.html
- https://le1a.github.io/article/20f7c031-1dd6-80e5-9c91-c325793a6c0e
- https://www.secevery.com/toBugList?page=39
- https://cn-sec.com/archives/tag/%E5%A5%91%E7%BA%A6%E9%94%81
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/books/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E7%B3%BB%E7%BB%9F%20dbtest%20RCE%E7%AE%80%E5%8D%95%E5%88%86%E6%9E%90.html
- https://github.com/zan8in/afrog/releases
