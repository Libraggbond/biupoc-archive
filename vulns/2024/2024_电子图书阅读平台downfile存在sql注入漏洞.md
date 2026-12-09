---
title: 电子图书阅读平台downFile存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: downFile
published: '2024-12-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5hi9-oNG450LgYh3D0mWL1cooxxkKqeyuvDTX1TEmr2Ntsl4QAxBtsfo_4F5O2_bny_VVZKOYlywQvXm-hJ0R2ensTZP13fbMtwQLb5BCl8
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0downFile.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/details/144241450
- https://www.ddpoc.com/DVB-2024-8540.html
- https://cn-sec.com/archives/3551441.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0downFile.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/hackoadmin/POC2/blob/main/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0downFile.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitea.com/Run0nceEx/POC
---

# 电子图书阅读平台downFile存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5hi9-oNG450LgYh3D0mWL1cooxxkKqeyuvDTX1TEmr2Ntsl4QAxBtsfo_4F5O2_bny_VVZKOYlywQvXm-hJ0R2ensTZP13fbMtwQLb5BCl8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：downFile
- **收录日期**：2024-12-03
- **PoC 状态**：Not yet public

## 描述

电子图书阅读平台是指提供电子书籍阅读和管理服务的在线平台，用户可以在这些平台上购买、下载、借阅、阅读和管理电子书。电子图书阅读平台downFile存在SQL注入漏洞，攻击者可通过该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0downFile.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/details/144241450
- https://www.ddpoc.com/DVB-2024-8540.html
- https://cn-sec.com/archives/3551441.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0downFile.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/hackoadmin/POC2/blob/main/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0/%E7%94%B5%E5%AD%90%E5%9B%BE%E4%B9%A6%E9%98%85%E8%AF%BB%E5%B9%B3%E5%8F%B0downFile.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitea.com/Run0nceEx/POC
