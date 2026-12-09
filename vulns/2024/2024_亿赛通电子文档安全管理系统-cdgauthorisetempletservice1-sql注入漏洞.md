---
title: 亿赛通电子文档安全管理系统 CDGAuthoriseTempletService1 SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aB_BeKzHXy4lXl4sZdH2dE74ZBeLQSDB_EHkW3skqo-uuAKLYx7dT0OMGhFswDoaEfPLnRUKI07ooyqJrl4Cgypc7Igl9-ZUnN33C3r23Le0Mr7CT7fCo7WLNK97RWMq_o5DsQcF0cZVnl92niE
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FCDGAuthoriseTempletService1%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19611).md
- https://starmap.dbappsecurity.com.cn/info/6774
- https://ddpoc.com/DVB-2024-7848.html
- https://cn-sec.com/archives/3064948.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FCDGAuthoriseTempletService1%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19611).md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://get-shell.com/3601.html
---

# 亿赛通电子文档安全管理系统 CDGAuthoriseTempletService1 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aB_BeKzHXy4lXl4sZdH2dE74ZBeLQSDB_EHkW3skqo-uuAKLYx7dT0OMGhFswDoaEfPLnRUKI07ooyqJrl4Cgypc7Igl9-ZUnN33C3r23Le0Mr7CT7fCo7WLNK97RWMq_o5DsQcF0cZVnl92niE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-08-07
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统的CDGAuthoriseTempletService1接口存在SQL注入漏洞。攻击者可以通过构造特定的POST请求，利用该漏洞对数据库执行任意SQL操作。该漏洞存在于/CDGServer3/CDGAuthoriseTempletService1接口，此漏洞可能导致数据库中的敏感信息泄露、篡改或删除，严重威胁系统的安全性和数据完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FCDGAuthoriseTempletService1%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19611).md
- https://starmap.dbappsecurity.com.cn/info/6774
- https://ddpoc.com/DVB-2024-7848.html
- https://cn-sec.com/archives/3064948.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FCDGAuthoriseTempletService1%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19611).md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://get-shell.com/3601.html
