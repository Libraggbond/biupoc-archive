---
title: 圣乔ERP系统 /erp/dwr/call/plaincall/SingleRowQueryConvertor.queryForString.dwr SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 圣乔ERP系统
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7wLTjtE1x4gbUvsExV6Rr0bOBviv7Mref3sorS-rSDmgeWET-5K8JxiH0Wr2zgGwu1ZagrVfGCQw5X7ZIt4FbiDCx9qT4G5goOeeWDyy1SVtjQbPc0BZ5Y4dW-dRqITjjbH3ri0OaGBoo66jaicJroH993KHtA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FSingleRowQueryConvertor%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3522168.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FqueryForString%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.vulncheck.com/advisories/st-joes-erp-system-sqli
- https://cn-sec.com/archives/3589990.html
- https://cn-sec.com/archives/3550682.html
- https://cve.imfht.com/intel/447583?lang=en
- https://www.ddpoc.com/DVB-2024-8569.html
- https://ddpoc.com/DVB-2024-8570.html
---

# 圣乔ERP系统 /erp/dwr/call/plaincall/SingleRowQueryConvertor.queryForString.dwr SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7wLTjtE1x4gbUvsExV6Rr0bOBviv7Mref3sorS-rSDmgeWET-5K8JxiH0Wr2zgGwu1ZagrVfGCQw5X7ZIt4FbiDCx9qT4G5goOeeWDyy1SVtjQbPc0BZ5Y4dW-dRqITjjbH3ri0OaGBoo66jaicJroH993KHtA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：圣乔ERP系统
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

圣乔ERP系统是杭州圣乔科技有限公司开发的一款企业级管理软件，旨在为企业提供一套全面、集成化的管理解决方案，帮助企业实现资源的优化配置和高效利用。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FSingleRowQueryConvertor%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3522168.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FqueryForString%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.vulncheck.com/advisories/st-joes-erp-system-sqli
- https://cn-sec.com/archives/3589990.html
- https://cn-sec.com/archives/3550682.html
- https://cve.imfht.com/intel/447583?lang=en
- https://www.ddpoc.com/DVB-2024-8569.html
- https://ddpoc.com/DVB-2024-8570.html
